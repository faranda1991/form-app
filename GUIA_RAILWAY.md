# 🚂 GUÍA SIMPLE: Subir tu App a Railway (SIN GitHub)

## ✅ Tu aplicación está lista para Railway

Solo 3 archivos principales:
- `app.py` - Tu aplicación Flask
- `config.py` - Configuración automática de Railway
- `utils.py` - Funciones auxiliares
- `schema.sql` - Estructura de base de datos (embajadas, clientes, citas)

---

# 🚀 PASOS PARA DESPLEGAR (5 minutos)

## 1️⃣ Instalar Railway CLI

Abre **PowerShell como Administrador** y ejecuta:

```powershell
iwr https://railway.app/install.ps1 | iex
```

✅ Cierra y vuelve a abrir PowerShell después de instalar

---

## 2️⃣ Login en Railway

```bash
railway login
```

✅ Se abre el navegador → Crea cuenta gratis con GitHub, Google o email

---

## 3️⃣ Ir a tu carpeta del proyecto

```bash
cd c:\Proyectos\altafront_original
```

---

## 4️⃣ Crear proyecto en Railway

```bash
railway init
```

✅ Te pregunta el nombre → Escribe: `gestion-embajadas` (o el que quieras)

---

## 5️⃣ Agregar base de datos MySQL

```bash
railway add
```

✅ Selecciona **MySQL** de la lista  
✅ Espera 30 segundos mientras se crea

---

## 6️⃣ Crear las tablas en la base de datos

```bash
# Conectar a MySQL
railway connect MySQL
```

✅ Esto abre la consola MySQL. Ahora pega esto:

```sql
source c:/Proyectos/altafront_original/schema.sql
```

✅ Verifica que funcionó:

```sql
SHOW TABLES;
```

Deberías ver:
- `embajadas`
- `clientes`
- `asociacion_cliente_embajada`

✅ Ver las embajadas de ejemplo:

```sql
SELECT * FROM embajadas;
```

✅ Salir de MySQL:

```sql
exit
```

---

## 7️⃣ Configurar SECRET KEY

```bash
railway variables set SECRET_KEY=mi_clave_super_secreta_cambiame_123
```

---

## 8️⃣ Desplegar tu aplicación 🚀

```bash
railway up
```

✅ Railway sube tu código  
✅ Instala las dependencias  
✅ Inicia tu aplicación  
✅ **Espera 2-3 minutos**

---

## 9️⃣ Generar URL pública

```bash
railway domain
```

✅ Te da una URL como: `https://gestion-embajadas.up.railway.app`

---

# 🎉 ¡LISTO! Tu app está en internet

Abre la URL en tu navegador y prueba:
1. Llena el formulario
2. Registra un cliente
3. Verifica que se guarde en la base de datos

---

# 📊 Ver los datos en la base de datos

```bash
railway connect MySQL
```

Dentro de MySQL:

```sql
-- Ver todos los clientes registrados
SELECT * FROM clientes;

-- Ver todas las citas
SELECT * FROM asociacion_cliente_embajada;

-- Ver embajadas disponibles
SELECT * FROM embajadas WHERE status='active';
```

---

# 🔄 Actualizar tu aplicación

Cuando hagas cambios en tu código:

```bash
cd c:\Proyectos\altafront_original
railway up
```

¡Railway lo redesplegará automáticamente!

---

# 🔧 Comandos Útiles

```bash
# Ver logs en tiempo real
railway logs

# Abrir el dashboard web
railway open

# Ver todas las variables de entorno
railway variables

# Ver estado del deployment
railway status
```

---

# 💰 Plan Gratuito

✅ **$5 USD de crédito mensual** (renovable cada mes)  
✅ Suficiente para:  
  - Base de datos MySQL (~$2/mes)  
  - Aplicación web (~$2/mes)  
✅ **GRATIS para siempre** si usas menos de $5/mes

---

# 🐛 Solución de Problemas

### Error: "Command not found: railway"

```bash
# Cerrar y abrir PowerShell después de instalar
# O reiniciar la computadora
```

### Error: "Can't connect to database"

```bash
# Verificar que agregaste MySQL:
railway add
# Selecciona MySQL
```

### Error: "Table doesn't exist"

```bash
# Importar el schema.sql:
railway connect MySQL
source c:/Proyectos/altafront_original/schema.sql
exit
```

### Ver logs de errores:

```bash
railway logs
```

---

# 📞 Ayuda

- **Documentación**: https://docs.railway.app
- **Discord**: https://discord.gg/railway (muy activos)

---

# 📋 Resumen de tu Base de Datos

## Tabla: `embajadas`
- `id` - ID único
- `ciudad` - Ciudad de la embajada
- `pais` - País
- `status` - active/inactive

**Ya incluye 20 embajadas de ejemplo** (Madrid, Barcelona, Buenos Aires, etc.)

## Tabla: `clientes`
- `id` - ID único del cliente
- `nombre` - Nombre
- `apellido` - Apellido
- `fecha_nacimiento` - Fecha de nacimiento
- `numero_pasaporte` - Número de pasaporte
- `RUT` - RUT (opcional)
- `nacionalidad` - País
- `telefono` - Teléfono
- `correo_embajada` - Email generado automáticamente
- `password_correo_embajada` - Password generado automáticamente

## Tabla: `asociacion_cliente_embajada`
- `cliente_id` - ID del cliente
- `embajada_id` - ID de la embajada
- `fecha_turno` - Fecha de la cita
- `status` - pendiente/confirmada/cancelada/completada

---

¡Eso es todo! Tu aplicación está lista para usarse 🎉
