# app.py

from flask import Flask, request, render_template, redirect, url_for, flash
import re
from datetime import datetime
from utils import get_embajadas, date_range, generar_correo, generar_password, get_db_connection, close_db_connection
import os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'una_clave_secreta')  # Para mensajes flash

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            # Lista de campos obligatorios sin RUT
            required_fields = ['apellido', 'nombre', 'fecha_nacimiento', 'telefono', 
                               'nacionalidad', 'numero_pasaporte']
            for field in required_fields:
                if not request.form.get(field):
                    flash("Todos los campos obligatorios deben ser completados", 'error')
                    return redirect(url_for('index'))

            # Para RUT, si no se envía (porque está deshabilitado), asignamos None
            rut_value = request.form.get('RUT')
            if not rut_value:
                rut_value = None
            else:
                # Si se envió, validar que sean 8 dígitos
                if not re.match(r'^\d{8}$', rut_value):
                    flash("Formato de RUT inválido. Debe ser 8 dígitos", 'error')
                    return redirect(url_for('index'))

            # Validar el teléfono (ya formateado desde el front-end con intl-tel-input)
            if not re.match(r'^\d{9,15}$', request.form['telefono']):
                flash("Formato de teléfono inválido. Solo números, 9-15 dígitos", 'error')
                return redirect(url_for('index'))

            # Procesar solicitudes de citas
            busqueda_data = []
            for key in request.form:
                if key.startswith('busqueda[') and key.endswith('][date_range]'):
                    idx = key.split('[')[1].split(']')[0]
                    date_range_val = request.form.get(f'busqueda[{idx}][date_range]')
                    embajada_ids = request.form.getlist(f'busqueda[{idx}][embajada_ids][]')

                    if not date_range_val or not embajada_ids:
                        flash("Debe completar todos los campos de cada cita", 'error')
                        return redirect(url_for('index'))

                    try:
                        fecha_desde, fecha_hasta = [d.strip() for d in date_range_val.split(' - ')]
                        datetime.strptime(fecha_desde, '%Y-%m-%d')
                        datetime.strptime(fecha_hasta, '%Y-%m-%d')
                    except Exception as e:
                        flash("Formato de fecha inválido. Usar YYYY-MM-DD", 'error')
                        return redirect(url_for('index'))

                    busqueda_data.append({
                        'fecha_desde': fecha_desde,
                        'fecha_hasta': fecha_hasta,
                        'embajada_ids': embajada_ids
                    })

            # Generar credenciales automáticas
            correo_embajada = generar_correo(request.form['nombre'], request.form['apellido'])
            password_correo_embajada = generar_password()

            # Conexión a la base de datos Railway
            connection = get_db_connection()
            try:
                with connection.cursor() as cursor:
                    # 1. Insertar el cliente
                    sql_insert = """INSERT INTO clientes 
                        (nombre, apellido, fecha_nacimiento, tipo_documento, numero_pasaporte, nacionalidad, 
                         telefono, correo_embajada, password_correo_embajada, pais_de_residencia, codigo_referido, RUT)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                    """
                    cursor.execute(sql_insert, (
                        request.form['nombre'],
                        request.form['apellido'],
                        request.form['fecha_nacimiento'],
                        request.form.get('tipo_documento', 'Pasaporte'),
                        request.form['numero_pasaporte'],
                        request.form['nacionalidad'],
                        request.form['telefono'],
                        correo_embajada,
                        password_correo_embajada,
                        request.form['nacionalidad'],   # pais_de_residencia
                        request.form.get('codigo_referido'),
                        rut_value
                    ))
                    connection.commit()

                    # 2. Actualizar el id del cliente recién insertado
                    sql_update_id = """
                    UPDATE clientes 
                    SET id = (
                        SELECT max_id FROM (
                            SELECT MAX(id) + 1 AS max_id 
                            FROM clientes 
                            WHERE id < 9999
                        ) AS temp_table
                    )
                    WHERE id = (
                        SELECT current_id FROM (
                            SELECT MAX(id) AS current_id 
                            FROM clientes
                        ) AS temp_table2
                    )
                    """
                    cursor.execute(sql_update_id)
                    connection.commit()

                    # 3. Recuperar el nuevo id actualizado
                    sql_get_new_id = """
                    SELECT MAX(id) AS new_id
                    FROM clientes
                    WHERE id < 9999
                    """
                    cursor.execute(sql_get_new_id)
                    row = cursor.fetchone()
                    if row and row['new_id']:
                        cliente_id = row['new_id']
                    else:
                        raise Exception("No se pudo obtener el nuevo id del cliente.")

                    # 4. Insertar las citas usando el id actualizado
                    sql_cita = """INSERT INTO asociacion_cliente_embajada 
                        (cliente_id, embajada_id, fecha_turno)
                        VALUES (%s, %s, %s)
                    """
                    for busq in busqueda_data:
                        for single_date in date_range(busq['fecha_desde'], busq['fecha_hasta']):
                            for emb_id in busq['embajada_ids']:
                                cursor.execute(sql_cita, (
                                    cliente_id,
                                    emb_id,
                                    single_date.strftime('%Y-%m-%d')
                                ))

                    connection.commit()
                    flash("Solicitud registrada exitosamente! Se han creado las citas solicitadas.", 'success')

            except Exception as e:
                connection.rollback()
                flash(f"Error en la base de datos: {str(e)}", 'error')
            finally:
                close_db_connection(connection)

        except Exception as e:
            flash(f"Error en el sistema: {str(e)}", 'error')

        return redirect(url_for('index'))

    # GET: Mostrar formulario
    embajadas = get_embajadas()
    return render_template('index.html', embajadas=embajadas)


if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
