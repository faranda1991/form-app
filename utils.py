# utils.py

import pymysql
from datetime import datetime, timedelta
import random
from config import MYSQL_CONFIG
import unicodedata
import string

def get_db_connection():
    """
    Obtiene una conexión a la base de datos Railway MySQL.
    """
    connection = pymysql.connect(
        host=MYSQL_CONFIG['host'],
        port=MYSQL_CONFIG['port'],
        user=MYSQL_CONFIG['user'],
        password=MYSQL_CONFIG['password'],
        db=MYSQL_CONFIG['db'],
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    return connection

def close_db_connection(connection):
    """Cierra la conexión a la base de datos"""
    if connection:
        connection.close()

def get_embajadas():
    """
    Obtiene la lista de embajadas activas.
    """
    embajadas = []
    connection = None
    try:
        connection = get_db_connection()
        with connection.cursor() as cursor:
            sql = "SELECT id, ciudad, pais FROM embajadas WHERE status='active' ORDER BY ciudad"
            cursor.execute(sql)
            embajadas = cursor.fetchall()
    except Exception as e:
        print("Error consultando embajadas:", e)
    finally:
        close_db_connection(connection)
    return embajadas

def date_range(start_date, end_date):
    """
    Genera un rango de fechas entre start_date y end_date (inclusive)
    """
    start = datetime.strptime(start_date, '%Y-%m-%d').date()
    end = datetime.strptime(end_date, '%Y-%m-%d').date()
    delta = timedelta(days=1)
    current = start
    while current <= end:
        yield current
        current += delta

import unicodedata
import string

def limpiar_texto_correo(texto):
    """
    Elimina acentos y filtra solo caracteres válidos para el correo:
    Letras minúsculas sin acento y números del 1 al 9 (sin 0).
    """
    # Normalizar (quita acentos)
    texto = unicodedata.normalize('NFKD', texto)
    texto = texto.encode('ASCII', 'ignore').decode('ASCII')
    # Pasar a minúscula
    texto = texto.lower()
    # Filtrar solo caracteres permitidos
    caracteres_permitidos = set("qwertyuiopasdfghjklzxcvbnm123456789")
    texto_filtrado = ''.join(c for c in texto if c in caracteres_permitidos)
    return texto_filtrado

def generar_correo(nombre, apellido):
    """
    Genera correo en el formato:
      nombre + apellido + 4 números aleatorios + @gmail.com
    Solo con letras y números permitidos, sin espacios ni símbolos.
    """
    nombre_limpio = limpiar_texto_correo(nombre.strip().split()[0])
    apellido_limpio = limpiar_texto_correo(apellido.strip().split()[0])
    numeros = ''.join(str(random.randint(1, 9)) for _ in range(4))  # solo 1-9
    return f"{nombre_limpio}{apellido_limpio}{numeros}@gmail.com"



def generar_password():
    """
    Genera el password en el formato:
      4 letras (de: qwertupadfghkxvbnm) + 2 números (de: 23456789) + !!
    """
    letras_posibles = "qwertupadfghkxvbnm"
    numeros_posibles = "23456789"
    letras = ''.join(random.choice(letras_posibles) for _ in range(4))
    numeros = ''.join(random.choice(numeros_posibles) for _ in range(2))
    return letras + numeros + "!!"
