# ==============================================================================
# ARCHIVO: db_leads.py
# ¿Por qué?: Aislamos toda la lógica de conexión y escritura a PostgreSQL en su propio módulo.
# ¿Para qué?: Soportar leads de México, Canadá y Global con blindaje total contra SQL Injection.
# ==============================================================================

import os
import re
import psycopg2
from dotenv import load_dotenv

# ¿Por qué?: Cargamos variables desde .env en local sin interferir con las variables de entorno de Render.
# ¿Para qué?: Leer DATABASE_URL de forma segura sin exponer credenciales en el código.
load_dotenv()


def obtener_conexion():
    """
    ¿Por qué?: Abre una conexión fresca contra Neon PostgreSQL usando DATABASE_URL.
    ¿Para qué?: Garantizar sesiones limpias y error descriptivo si falta la variable de entorno.
    """
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        raise RuntimeError("Falta la variable de entorno DATABASE_URL.")
    return psycopg2.connect(db_url)


def extraer_lada(telefono_limpio):
    """
    ¿Por qué?: Clasifica códigos de área tanto para México (10 o 12 dígitos con 52) como para Canadá/EE. UU. (+1) y Global.
    ¿Para qué?: Mantener tus consultas geográficas en DBeaver limpias y compatibles con VARCHAR(5) sin truncamientos.
    """
    if not telefono_limpio or len(telefono_limpio) < 3:
        return None

    # ¿Por qué?: Si un cliente mexicano escribe +52 + 10 dígitos (12 dígitos en total), quitamos el prefijo 52.
    # ¿Para qué?: Clasificar 529981234567 igual que 9981234567 bajo la LADA '998' (Cancún).
    if len(telefono_limpio) == 12 and telefono_limpio.startswith("52"):
        tel_mx = telefono_limpio[2:]
        return tel_mx[:2] if tel_mx[:2] in ("55", "33", "81") else tel_mx[:3]

    # ¿Por qué?: Regla estándar nacional de 10 dígitos (CDMX 55, GDL 33, MTY 81 y resto a 3 dígitos).
    # ¿Para qué?: Preservar 100% compatibilidad con tus registros históricos de México.
    if len(telefono_limpio) == 10:
        if telefono_limpio[:2] in ("55", "33", "81"):
            return telefono_limpio[:2]
        return telefono_limpio[:3]

    # ¿Por qué?: Si tiene 11 dígitos iniciando con '1' (Canadá / EE. UU., ej. 1514... Montreal o 1416... Toronto).
    # ¿Para qué?: Guardar '1514' (4 caracteres) para distinguir inmediatamente el código de área norteamericano en DBeaver.
    if len(telefono_limpio) == 11 and telefono_limpio.startswith("1"):
        return telefono_limpio[:4]

    # ¿Por qué?: Para cualquier otro prefijo internacional (11 a 15 dígitos).
    # ¿Para qué?: Guardar los primeros 4 dígitos del código de país/área sin exceder el límite de columna.
    return telefono_limpio[:4]


def registrar_lead(
    nombre_negocio,
    giro,
    diseno_variante,
    eslogan,
    telefono_raw,
    utm_source="organico",
    idioma_lead="es",
    moneda_cotizacion="MXN"
):
    """
    ¿Por qué?: Inserta un nuevo prospecto en leads_demo_web con parámetros seguros (%s) incluyendo idioma y moneda.
    ¿Para qué?: Alimentar tu analítica internacional (MXN/CAD/USD y ES/EN/FR) y retornar el lead_id al navegador.
    """
    telefono_limpio = re.sub(r"\D", "", str(telefono_raw))
    lada = extraer_lada(telefono_limpio)

    # ¿Por qué?: Incluimos idioma_lead y moneda_cotizacion en el INSERT con RETURNING id.
    # ¿Para qué?: Capturar el contexto completo del prospecto en una sola operación atómica.
    sql = """
        INSERT INTO leads_demo_web (
            nombre_negocio,
            giro,
            diseno_variante,
            eslogan,
            telefono,
            lada,
            utm_source,
            idioma_lead,
            moneda_cotizacion
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        RETURNING id;
    """

    valores = (
        nombre_negocio.strip()[:150],
        giro.strip()[:50],
        diseno_variante.strip()[:30],
        (eslogan or "").strip()[:200],
        telefono_limpio[:20],
        lada,
        (utm_source or "organico").strip()[:60],
        (idioma_lead or "es").strip().lower()[:5],
        (moneda_cotizacion or "MXN").strip().upper()[:5]
    )

    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, valores)
            lead_id = cur.fetchone()[0]
    return lead_id


def registrar_cotizacion(
    lead_id,
    paquete_elegido,
    diseno_variante_cotizacion,
    problematicas_negocio=None,
    moneda_cotizacion=None
):
    """
    ¿Por qué?: Actualiza la fila del prospecto al hacer clic en 'Cotizar por WhatsApp'.
    ¿Para qué?: Registrar paquete, variante A/B, problemáticas Dale Carnegie y la moneda exacta con la que cotizó.
    """
    problematicas_limpias = (problematicas_negocio or "").strip()[:500] or None
    moneda_limpia = (moneda_cotizacion or "").strip().upper()[:5] or None

    # ¿Por qué?: Usamos COALESCE(%s, moneda_cotizacion) en el UPDATE.
    # ¿Para qué?: Actualizar la divisa si el cliente la cambió dentro de la demo, o conservar la inicial si viene vacía.
    sql = """
        UPDATE leads_demo_web
        SET
            hizo_clic_cotizar = TRUE,
            paquete_elegido = %s,
            diseno_variante_cotizacion = %s,
            problematicas_negocio = %s,
            moneda_cotizacion = COALESCE(%s, moneda_cotizacion),
            fecha_clic_cotizar = CURRENT_TIMESTAMP
        WHERE id = %s;
    """

    with obtener_conexion() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (
                paquete_elegido.strip()[:40],
                (diseno_variante_cotizacion or "v1").strip()[:30],
                problematicas_limpias,
                moneda_limpia,
                int(lead_id)
            ))