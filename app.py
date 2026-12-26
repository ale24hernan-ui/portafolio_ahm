import os
import re
from flask import Flask, render_template, request, jsonify, abort, redirect, url_for, session
# ¿Por qué?: Importamos el lector de proyectos desde nuestro catálogo central.
# ¿Para qué?: Dibujar los proyectos y sprints ordenados por prioridad y en el idioma activo.
from data.proyectos_catalogo import obtener_proyectos
from data.certificados_catalogo import obtener_certificados
from plantillas_catalogo import CATALOGO_PLANTILLAS, obtener_nichos_activos
from db_leads import registrar_lead, registrar_cotizacion

# ¿Por qué?: Importamos nuestro nuevo servicio i18n desde services/i18n.py (reemplaza a traducciones.py).
# ¿Para qué?: Leer los archivos locales/*.json con respaldo automático en cascada (ES -> EN -> FR).
from services.i18n import IDIOMAS_VALIDOS, obtener_textos

app = Flask(__name__)

# ¿Por qué?: Clave secreta para firmar cookies de sesión (en Render puedes definir SECRET_KEY en Environment Variables).
# ¿Para qué?: Mantener persistente session['lang'] entre todas las rutas de soymonroy.com.
app.secret_key = os.getenv("SECRET_KEY", "soymonroy-i18n-clave-segura-2026")


# =========================================================
# MOTOR GLOBAL DE INTERNACIONALIZACIÓN (FASE 0)
# =========================================================

# ¿Por qué?: Decorador @app.before_request que se ejecuta automáticamente ANTES de cualquier ruta.
# ¿Para qué?: Si compartes 'soymonroy.com/tecnologia?lang=fr' en tu CV de Canadá, fija francés al primer clic y lo recuerda en todo el sitio.
@app.before_request
def capturar_idioma_url():
    lang_url = request.args.get("lang", "").strip().lower()
    if lang_url in IDIOMAS_VALIDOS:
        session["lang"] = lang_url


# ¿Por qué?: Decorador @app.context_processor que inyecta variables globales a todas las plantillas Jinja2.
# ¿Para qué?: Que tanto base.html como apex_resultados.html, demos.html y creatupaginaweb reciban 'lang' y 't' automáticamente.
@app.context_processor
def inyectar_idioma():
    lang_actual, textos = obtener_textos(session.get("lang", "es"))
    return {
        "lang": lang_actual,
        "t": textos,
        "obtener_certificados": lambda rama: obtener_certificados(rama, lang_actual),
        # ¿Por qué?: Exponemos obtener_proyectos ya ligado al idioma activo de la sesión.
        # ¿Para qué?: Que tecnologia.html solo pida obtener_proyectos('sistemas') u obtener_proyectos('ml').
        "obtener_proyectos": lambda cat: obtener_proyectos(cat, lang_actual)
    }

# ¿Por qué?: Ruta dedicada para los botones ES | EN | FR de _selector_idioma.html.
# ¿Para qué?: Actualizar el idioma en sesión y devolver al visitante exactamente a la ruta donde hizo clic.
@app.route('/idioma/<lang>')
def cambiar_idioma(lang):
    if lang in IDIOMAS_VALIDOS:
        session["lang"] = lang

    # ¿Por qué?: Validamos que 'next' sea una ruta relativa interna (empieza con '/' y no con '//').
    # ¿Para qué?: Proteger contra redirecciones abiertas (Open Redirect) manteniendo navegación fluida.
    next_url = request.args.get("next", "")
    if not next_url.startswith("/") or next_url.startswith("//"):
        next_url = url_for("home")

    return redirect(next_url)

# =========================================================
# RUTAS DEL ECOSISTEMA INTEGRAL (5 VISTAS ORIGINALES)
# =========================================================

@app.route('/')
def home():
    return render_template('index.html', active_page='home')


@app.route('/tecnologia')
def tecnologia():
    return render_template('tecnologia.html', active_page='tecnologia')


@app.route('/logistica')
def logistica():
    return render_template('logistica.html', active_page='logistica')


@app.route('/arte')
def arte():
    return render_template('arte.html', active_page='arte')


@app.route('/softskills')
def softskills():
    return render_template('softskills.html', active_page='softskills')


# =========================================================
# MOTOR ESCALABLE: SOYMONROY.COM/CREATUPAGINAWEB (SALA DE VENTAS)
# =========================================================

# ¿Por qué?: Ruta principal dedicada exclusivamente a la vitrina comercial de páginas web.
# ¿Para qué?: Cumplir la regla de Marca Dual y dibujar automáticamente las tarjetas leyendo plantillas_catalogo.py.
@app.route('/creatupaginaweb')
def creatupaginaweb_index():
    # ¿Por qué?: Obtenemos únicamente los nichos con activo=True ordenados por prioridad.
    # ¿Para qué?: Mostrar Salud y Fitness en Fase 1 sin tocar el HTML cuando actives los otros 4 en Fase 2.
    nichos_activos = obtener_nichos_activos()

    # ¿Por qué?: Construimos un diccionario ligero {nicho_slug: {v1: 'Nombre', v2: 'Nombre'}}.
    # ¿Para qué?: Enviarlo al JavaScript para que muestre el selector de estilos solo si un nicho tiene 2+ diseños.
    mapa_variantes = {
        nicho["slug"]: {v_slug: v_info["nombre"] for v_slug, v_info in nicho["variantes"].items()}
        for nicho in nichos_activos
    }

    return render_template(
        'creatupaginaweb/index_generador.html',
        nichos_activos=nichos_activos,
        mapa_variantes=mapa_variantes
    )


# ¿Por qué?: Endpoint API que recibe el formulario vía fetch() en formato JSON.
# ¿Para qué?: Validar los 4 datos + honeypot, insertar el lead en PostgreSQL y devolver el lead_id y la URL destino.
@app.route('/api/creatupaginaweb/registrar', methods=['POST'])
def api_registrar_lead():
    # ¿Por qué?: Usamos get_json(silent=True) con respaldo {}.
    # ¿Para qué?: Evitar caídas con error 400 crudo si alguien manda una petición mal formada.
    datos = request.get_json(silent=True) or {}

    # 1. PROTECCIÓN ANTI-BOTS (HONEYPOT)
    # ¿Por qué?: Revisamos el campo trampa oculto 'sitio_actual_hp' que un humano nunca ve ni llena.
    # ¿Para qué?: Descartar bots silenciosamente sin ensuciar tu tabla leads_demo_web en PostgreSQL.
    if str(datos.get("sitio_actual_hp", "")).strip():
        return jsonify({
            "ok": True,
            "lead_id": None,
            "redirect_url": "/creatupaginaweb/salud/v1"
        }), 200

    # 2. EXTRACCIÓN Y LIMPIEZA DE DATOS
    nombre_negocio = str(datos.get("nombre_negocio", "")).strip()
    giro = str(datos.get("giro", "")).strip().lower()
    variante = str(datos.get("diseno_variante", "v1")).strip().lower()
    eslogan = str(datos.get("eslogan", "")).strip()[:120]
    telefono_limpio = re.sub(r"\D", "", str(datos.get("telefono", "")))
    utm_source = str(datos.get("utm_source", "organico")).strip()[:60] or "organico"

    # 3. VALIDACIONES DE NEGOCIO
    if len(nombre_negocio) < 2:
        return jsonify({"ok": False, "error": "Escribe el nombre de tu negocio (mínimo 2 caracteres)."}), 400

    if len(telefono_limpio) != 10:
        return jsonify({"ok": False, "error": "Ingresa un número de WhatsApp válido de 10 dígitos."}), 400

    # ¿Por qué?: Validamos que el giro exista y esté encendido en el catálogo central.
    # ¿Para qué?: Impedir que alguien inyecte rutas inexistentes o nichos apagados en tu base de datos.
    info_nicho = CATALOGO_PLANTILLAS.get(giro)
    if not info_nicho or not info_nicho.get("activo"):
        return jsonify({"ok": False, "error": "Selecciona un giro de negocio disponible."}), 400

    # ¿Por qué?: Verificamos que la variante elegida esté activa; si no, caemos por defecto a 'v1'.
    # ¿Para qué?: Garantizar resiliencia si un estilo cambia mientras el usuario tenía abierta la pestaña.
    info_variante = info_nicho["variantes"].get(variante)
    if not info_variante or not info_variante.get("activo"):
        variante = "v1"

    # 4. REGISTRO EN POSTGRESQL
    try:
        lead_id = registrar_lead(
            nombre_negocio=nombre_negocio,
            giro=giro,
            diseno_variante=variante,
            eslogan=eslogan,
            telefono_raw=telefono_limpio,
            utm_source=utm_source
        )
    except Exception as error:
        # ¿Por qué?: Imprimimos el detalle en logs de consola/Render, pero devolvemos un mensaje amigable al cliente.
        # ¿Para qué?: Nunca exponer contraseñas ni detalles internos de PostgreSQL en el navegador.
        app.logger.error(f"Error al registrar lead en PostgreSQL: {error}")
        return jsonify({"ok": False, "error": "Tuvimos un detalle temporal al preparar tu muestra. Intenta de nuevo."}), 500

    # ¿Por qué?: Devolvemos el lead_id y la URL dinámica calculada por el servidor.
    # ¿Para qué?: Que generador_form.js guarde el ID en sessionStorage y redirija a /creatupaginaweb/<giro>/<variante>.
    return jsonify({
        "ok": True,
        "lead_id": lead_id,
        "redirect_url": f"/creatupaginaweb/{giro}/{variante}"
    }), 201


# ¿Por qué?: Endpoint API para registrar la intención real de compra al dar clic en 'Cotizar por WhatsApp'.
# ¿Para qué?: Dejar listo el backend de tracking para la Etapa 2 y alimentar tus consultas de pipeline MXN en DBeaver.
# ¿Por qué?: Endpoint API para registrar la intención real de compra al dar clic en 'Cotizar por WhatsApp'.
# ¿Para qué?: Guardar el paquete, la variante visual y las 3 problemáticas del negocio en PostgreSQL.
@app.route('/api/creatupaginaweb/cotizar', methods=['POST'])
def api_registrar_cotizacion():
    # ¿Por qué?: Leemos el JSON enviado por demo_loader.js con respaldo {} si viene vacío.
    # ¿Para qué?: Evitar errores 400 inesperados si la petición llega sin cuerpo válido.
    datos = request.get_json(silent=True) or {}

    # ¿Por qué?: Extraemos cada campo del diccionario JSON y limpiamos espacios sobrantes.
    # ¿Para qué?: Asegurar que los datos entren ordenados y sin basura antes de validarlos.
    lead_id = datos.get("lead_id")
    paquete = str(datos.get("paquete_elegido", "")).strip()
    variante_final = str(datos.get("diseno_variante_cotizacion", "v1")).strip()

    # ¿Por qué?: Extraemos el nuevo campo 'problematicas' y lo recortamos a 500 caracteres máximo.
    # ¿Para qué?: Recibir el texto libre del bloque Dale Carnegie protegiendo la base de datos de textos gigantes.
    problematicas = str(datos.get("problematicas", "")).strip()[:500]

    # ¿Por qué?: Lista blanca exacta de los 3 códigos oficiales de paquete.
    # ¿Para qué?: Proteger la integridad de la Consulta SQL #4 (Valor potencial en MXN).
    paquetes_validos = {"esencial_6500", "completo_12500", "medida_24000"}
    if not lead_id or paquete not in paquetes_validos:
        return jsonify({"ok": False, "error": "Datos de cotización incompletos."}), 400

    # ¿Por qué?: Llamamos a registrar_cotizacion pasando ahora los 4 argumentos (incluyendo problematicas).
    # ¿Para qué?: Ejecutar el UPDATE en PostgreSQL para que las problemáticas aparezcan en DBeaver.
    try:
        registrar_cotizacion(
            lead_id=lead_id,
            paquete_elegido=paquete,
            diseno_variante_cotizacion=variante_final,
            problematicas_negocio=problematicas
        )
        return jsonify({"ok": True}), 200
    except Exception as error:
        # ¿Por qué?: Registramos el error real en consola/Render pero respondemos limpio al navegador.
        # ¿Para qué?: Facilitar tu depuración sin exponer detalles técnicos de PostgreSQL al cliente.
        app.logger.error(f"Error al actualizar cotización: {error}")
        return jsonify({"ok": False}), 500

# ¿Por qué?: Doble decorador apuntando a una sola función controladora.
# ¿Para qué?: Atender tanto atajos cortos (/creatupaginaweb/salud) como variantes exactas (/creatupaginaweb/salud/v2).
@app.route('/creatupaginaweb/<nicho>')
@app.route('/creatupaginaweb/<nicho>/<variante>')
def mostrar_demo_web(nicho, variante="v1"):
    # 1. Validamos existencia y estado activo del nicho
    info_nicho = CATALOGO_PLANTILLAS.get(nicho)
    if not info_nicho or not info_nicho.get("activo"):
        abort(404)

    # 2. Validamos la variante solicitada con plan de contingencia (fallback elegante a v1)
    info_variante = info_nicho["variantes"].get(variante)
    if not info_variante or not info_variante.get("activo"):
        if variante != "v1" and info_nicho["variantes"].get("v1", {}).get("activo"):
            return redirect(url_for("mostrar_demo_web", nicho=nicho, variante="v1"))
        abort(404)

    # 3. Filtramos las variantes activas de este nicho para habilitar el selector [Estilo 1] [Estilo 2] cuando exista v2
    variantes_activas = {
        k: v for k, v in info_nicho["variantes"].items() if v.get("activo")
    }

    # 4. Renderizamos la plantilla HTML del nicho/variante pasándole sus metadatos
    return render_template(
        info_variante["template"],
        nicho_slug=nicho,
        nicho_nombre=info_nicho["nombre"],
        variante_slug=variante,
        variante_nombre=info_variante["nombre"],
        variantes_activas=variantes_activas
    )


# =========================================================
# CASOS DE ESTUDIO INTERACTIVOS Y LABORATORIOS EN VIVO
# =========================================================

# ¿Por qué?: Definimos una ruta dedicada exclusivamente a los resultados auditados de APEX.
# ¿Para qué?: Permitir que desde /tecnologia (o un enlace en LinkedIn) el visitante audite el ROI en vivo sin saturar la página principal.
@app.route('/apex-resultados')
def apex_resultados():
    # ¿Por qué?: Renderizamos la plantilla pública sanitizada desde la carpeta templates/.
    # ¿Para qué?: Mostrar KPIs reales, gráficas interactivas y simulador protegiendo al 100% la confidencialidad corporativa.
    return render_template('apex_resultados.html')


# ¿Por qué?: Movemos la ruta /demos ARRIBA de 'if __name__ == "__main__":'.
# ¿Para qué?: Garantizar que Flask registre la URL tanto en tu entorno local (VS Code) como en producción (Gunicorn/Render).
@app.route('/demos')
def ml_demos_hub():
    # ¿Por qué?: Renderizamos el archivo HTML del Hub interactivo de Machine Learning.
    # ¿Para qué?: Centralizar Sprint 14 y futuros laboratorios en soymonroy.com/demos.
    return render_template('demos.html')


# ¿Por qué?: Este bloque SIEMPRE debe ir al final absoluto del archivo app.py.
# ¿Para qué?: Arrancar el servidor de desarrollo local solo cuando todas las rutas de arriba ya fueron registradas en memoria.
if __name__ == '__main__':
    app.run(debug=True)