# ==============================================================================
# ARCHIVO: services/i18n.py
# ¿Por qué?: Aislamos toda la lógica de internacionalización (i18n) fuera de app.py.
# ¿Para qué?: Cargar traducciones JSON en memoria RAM, soportar cascada de respaldo y mantener app.py limpio.
# ==============================================================================

import json                     # ¿Por qué?: Librería nativa de Python. ¿Para qué?: Leer es.json, en.json y fr.json sin instalar nada extra.
from pathlib import Path        # ¿Por qué?: Manejo moderno de rutas de sistema. ¿Para qué?: Funcionar idéntico en Windows (local) y Linux (Render).

# ¿Por qué?: Definimos la tupla inmutable de códigos de idioma permitidos.
# ¿Para qué?: Validar cualquier parámetro de URL (?lang=) o ruta (/idioma/<lang>) contra una lista blanca segura.
IDIOMAS_VALIDOS = ("es", "en", "fr")

# ¿Por qué?: Usamos .parent.parent porque este archivo vive dentro de 'services/'.
# ¿Para qué?: Subir un nivel hasta la raíz 'portafolio_ahm/' y localizar la carpeta 'locales/' de forma absoluta.
LOCALES_DIR = Path(__file__).resolve().parent.parent / "locales"


def _cargar_json_crudos():
    """
    ¿Por qué?: Función interna que lee los 3 archivos JSON del disco una sola vez al arrancar Flask.
    ¿Para qué?: Evitar lecturas de disco en cada visita de usuario y acelerar el tiempo de respuesta.
    """
    crudos = {}
    for codigo in IDIOMAS_VALIDOS:
        ruta_archivo = LOCALES_DIR / f"{codigo}.json"
        # ¿Por qué?: Forzamos encoding="utf-8" de forma explícita.
        # ¿Para qué?: Garantizar compatibilidad con acentos y caracteres especiales en español y francés (é, è, ê, ç, ñ) en Windows.
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            crudos[codigo] = json.load(archivo)
    return crudos


def _fusionar_recursivo(base, capa_superior):
    """
    ¿Por qué?: Mezcla diccionarios anidados nivel por nivel (ej. t['base']['nav_inicio']).
    ¿Para qué?: Si falta una llave en francés, hereda automáticamente la de inglés o español sin lanzar KeyError (error 500).
    """
    resultado = dict(base)
    for clave, valor in capa_superior.items():
        if isinstance(valor, dict) and isinstance(resultado.get(clave), dict):
            resultado[clave] = _fusionar_recursivo(resultado[clave], valor)
        else:
            resultado[clave] = valor
    return resultado


def _construir_diccionarios_seguros():
    """
    ¿Por qué?: Precalculamos los 3 diccionarios ya fusionados al iniciar el servidor.
    ¿Para qué?: Aplicar cascada profesional (ES -> EN -> FR) una sola vez en arranque y servir diccionarios listos en cada petición.
    """
    crudos = _cargar_json_crudos()
    es_completo = crudos["es"]
    # ¿Por qué?: Inglés hereda cualquier llave faltante desde español.
    # ¿Para qué?: Evitar pantallas rotas mientras migramos páginas gradualmente en Fases 1, 2 y 3.
    en_seguro = _fusionar_recursivo(es_completo, crudos["en"])
    # ¿Por qué?: Francés hereda primero desde inglés (y en última instancia español).
    # ¿Para qué?: Ante un reclutador en Canadá francófono, mostrar una frase faltante en inglés antes que en español.
    fr_seguro = _fusionar_recursivo(en_seguro, crudos["fr"])

    return {
        "es": es_completo,
        "en": en_seguro,
        "fr": fr_seguro
    }


# ¿Por qué?: Ejecutamos la carga al importar el módulo.
# ¿Para qué?: Mantener el caché en memoria disponible para toda la aplicación.
TEXTOS_POR_IDIOMA = _construir_diccionarios_seguros()


def obtener_textos(codigo_lang):
    """
    ¿Por qué?: Punto de entrada público para app.py.
    ¿Para qué?: Devolver siempre una tupla limpia (lang_validado, diccionario_de_textos).
    """
    lang = codigo_lang if codigo_lang in IDIOMAS_VALIDOS else "es"
    return lang, TEXTOS_POR_IDIOMA[lang]