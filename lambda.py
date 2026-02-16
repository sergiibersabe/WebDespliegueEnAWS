import sys
import logging
import pymysql
import json
import os

# Configuración del Logger
logger = logging.getLogger()
logger.setLevel(logging.INFO)

# Leer variables de entorno
try:
    rds_host = os.environ['RDS_HOST']
    name = os.environ['RDS_USERNAME']
    password = os.environ['RDS_PASSWORD']
    db_name = os.environ['RDS_DB_NAME']
except KeyError:
    logger.error("ERROR: Faltan variables de entorno")
    sys.exit()

def crear_tabla_si_no_existe(conn):
    """Crea la tabla partidos si es la primera vez que se ejecuta"""
    crear_tabla_sql = """
    CREATE TABLE IF NOT EXISTS partidos (
        id INT AUTO_INCREMENT PRIMARY KEY,
        equipo_local VARCHAR(255) NOT NULL,
        equipo_visitante VARCHAR(255) NOT NULL,
        goles_local INT DEFAULT 0,
        goles_visitante INT DEFAULT 0,
        fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """
    try:
        with conn.cursor() as cur:
            cur.execute(crear_tabla_sql)
            conn.commit()
            logger.info("Verificación de tabla completada.")
    except Exception as e:
        logger.error("Error al crear la tabla")
        logger.error(e)

def lambda_handler(event, context):
    # Conexión a la BBDD
    try:
        conn = pymysql.connect(host=rds_host, user=name, passwd=password, db=db_name, connect_timeout=5)
    except pymysql.MySQLError as e:
        logger.error("ERROR: No se pudo conectar a RDS.")
        return {'statusCode': 500, 'body': str(e)}

    # Asegurar que la tabla existe
    crear_tabla_si_no_existe(conn)

    # Leer datos del evento
    try:
        if 'body' in event:
            if isinstance(event['body'], str):
                body = json.loads(event['body'])
            else:
                body = event['body']
        else:
            body = event

        equipo_local = body['local']
        equipo_visitante = body['visitante']
        goles_local = body['goles_local']
        goles_visitante = body['goles_visitante']
        
    except Exception as e:
        return {
            'statusCode': 400,
            'body': json.dumps('Error: Faltan datos (local, visitante, goles_local, goles_visitante)')
        }

    # Insertar en BBDD
    sql_string = "INSERT INTO partidos (equipo_local, equipo_visitante, goles_local, goles_visitante) VALUES (%s, %s, %s, %s)"
    
    try:
        with conn.cursor() as cur:
            cur.execute(sql_string, (equipo_local, equipo_visitante, goles_local, goles_visitante))
            conn.commit()
        
        return {
            'statusCode': 200,
            'body': json.dumps('¡Gol! Partido guardado correctamente.')
        }
    except Exception as e:
        logger.error(e)
        return {'statusCode': 500, 'body': json.dumps('Error interno SQL')}
    finally:
        conn.close()