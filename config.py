# config.py - Configuración para Railway MySQL
import os

# Configuración de la base de datos Railway
# Railway provee estas variables automáticamente cuando creas una base de datos MySQL
MYSQL_CONFIG = {
    'host': os.environ.get('MYSQLHOST', 'localhost'),
    'port': int(os.environ.get('MYSQLPORT', 3306)),
    'user': os.environ.get('MYSQLUSER', 'root'),
    'password': os.environ.get('MYSQLPASSWORD', ''),
    'db': os.environ.get('MYSQLDATABASE', 'railway')
}
