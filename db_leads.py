# ==============================================================================
# ARCHIVO: db_leads.py
# ¿Por qué?: Aislamos toda la lógica de conexión y escritura a PostgreSQL en su propio módulo.
# ¿Para qué?: Mantener app.py limpio, seguro contra SQL Injection y fácil de mantener o depurar.
# ==============================================================================

import os                                                        # ¿Por qué?: Módulo estándar del sistema. ¿Para qué?: Leer la variable de entorno DATABASE_URL.
import re                                                        # ¿Por qué?: Expresiones regulares. ¿Para qué?: Limpiar el teléfono dejando solo dígitos puros.
import psycopg2                                                  # ¿Por qué?: Driver oficial de PostgreSQL en Python. ¿Para qué?: Ejecutar INSERT y UPDATE hacia Neon/Supabase.
from dotenv import load_dotenv                                   # ¿Por qué?: Utilidad de python-dotenv. ¿Para qué?: Cargar el archivo .env automáticamente en entorno local.

# ¿Por qué?: Ejecutamos load_dotenv() al importar el módulo.
# ¿Para qué?: En local lee .env; en Render no afecta porque Render inyecta DATABASE_URL directo al sistema.
load_dotenv()


def obtener_conexion():
    """
    ¿Por qué?: Función fábrica que abre una conexión fresca a PostgreSQL.
    ¿Para qué?: Validar que DATABASE_URL exista y devolver la conexión lista para operar con SSL.
    """
    db_url = os.getenv("DATABASE_URL")                           # ¿Por qué?: Leemos la URL secreta del entorno. ¿Para qué?: Nunca escribir contraseñas en el código fuente.
    if not db_url:                                               # ¿Por qué?: Validación defensiva. ¿Para qué?: Mostrar un error claro si olvidaste configurar .env o Render.
        raise RuntimeError("Falta la variable de entorno DATABASE_URL.")
    return psycopg2.connect(db_url)                              # ¿Por qué?: Abrimos la sesión TCP/SSL contra Neon/Supabase. ¿Para qué?: Ejecutar consultas SQL seguras.


def extraer_lada(telefono_limpio):
    """
    ¿Por qué?: Regla telefónica oficial de México.
    ¿Para qué?: Extraer 2 dígitos para CDMX (55), Guadalajara (33) y Monterrey (81), y 3 dígitos para el resto del país (ej. 998 Cancún, 984 Playa).
    """
    if not telefono_limpio or len(telefono_limpio) < 3:          # ¿Por qué?: Protección contra cadenas vacías. ¿Para qué?: Evitar errores de índice.
        return None
    if telefono_limpio[:2] in ("55", "33", "81"):                # ¿Por qué?: Verificamos los 3 códigos metropolitanos de 2 dígitos. ¿Para qué?: Clasificar correctamente CDMX, GDL y MTY en DBeaver.
        return telefono_limpio[:2]
    return telefono_limpio[:3]                                   # ¿Por qué?: Para el resto de la república. ¿Para qué?: Obtener LADAs de 3 dígitos como 998, 999, 228, etc.


def registrar_lead(nombre_negocio, giro, diseno_variante, eslogan, telefono_raw, utm_source="organico"):
    """
    ¿Por qué?: Inserta un nuevo prospecto en leads_demo_web usando parámetros seguros (%s).
    ¿Para qué?: Guardar la inteligencia comercial y retornar el ID autoincremental al navegador para rastrear conversiones.
    """
    # ¿Por qué?: Eliminamos espacios, guiones o paréntesis del teléfono con regex.
    # ¿Para qué?: Guardar únicamente los 10 dígitos limpios y evitar basura analítica en PostgreSQL.
    telefono_limpio = re.sub(r"\D", "", str(telefono_raw))
    lada = extraer_lada(telefono_limpio)                         # ¿Por qué?: Calculamos la LADA en Python. ¿Para qué?: Acelerar tus consultas geográficas en DBeaver.

    # ¿Por qué?: Sentencia INSERT con cláusula RETURNING id.
    # ¿Para qué?: Recuperar en un solo viaje a la base el ID único asignado por SERIAL PRIMARY KEY.
    sql = """
        INSERT INTO leads_demo_web (
            nombre_negocio,
            giro,
            diseno_variante,
            eslogan,
            telefono,
            lada,
            utm_source
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING id;
    """

    # ¿Por qué?: Tupla de valores recortados al límite exacto de cada VARCHAR de la tabla.
    # ¿Para qué?: Evitar errores de truncamiento si un usuario pega un texto excesivamente largo.
    valores = (
        nombre_negocio.strip()[:150],
        giro.strip()[:50],
        diseno_variante.strip()[:30],
        (eslogan or "").strip()[:200],
        telefono_limpio[:20],
        lada,
        (utm_source or "organico").strip()[:60]
    )

    # ¿Por qué?: Usamos bloque 'with' doble (conexión y cursor).
    # ¿Para qué?: Garantizar commit automático si todo sale bien, rollback si hay error, y cierre seguro de recursos.
    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, valores)                            # ¿Por qué?: Pasamos valores aparte del SQL. ¿Para qué?: Blindaje total contra SQL Injection.
            lead_id = cur.fetchone()[0]                          # ¿Por qué?: Leemos la primera columna de la fila devuelta. ¿Para qué?: Obtener el entero del nuevo lead_id.
    return lead_id


def registrar_cotizacion(lead_id, paquete_elegido, diseno_variante_cotizacion):
    """
    ¿Por qué?: Actualiza la fila existente del prospecto cuando hace clic en 'Cotizar por WhatsApp'.
    ¿Para qué?: Medir tasa de conversión real, paquete elegido y qué variante visual (v1 vs v2) cerró el clic.
    """
    sql = """
        UPDATE leads_demo_web
        SET
            hizo_clic_cotizar = TRUE,
            paquete_elegido = %s,
            diseno_variante_cotizacion = %s,
            fecha_clic_cotizar = CURRENT_TIMESTAMP
        WHERE id = %s;
    """

    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (
                paquete_elegido.strip()[:40],
                (diseno_variante_cotizacion or "v1").strip()[:30],
                int(lead_id)
            ))