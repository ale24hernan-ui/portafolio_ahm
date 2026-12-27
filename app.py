import os
import re
from flask import Flask, render_template, request, jsonify, abort, redirect, url_for, session

# ¿Por qué?: Importamos nuestros catálogos desacoplados y el nuevo motor de precios multi-divisa.
# ¿Para qué?: Mantener app.py enfocado en enrutamiento mientras datos, precios e i18n viven en módulos propios.
from data.proyectos_catalogo import obtener_proyectos
from data.certificados_catalogo import obtener_certificados
from data.config_precios import MONEDAS_VALIDAS, moneda_sugerida_por_idioma, obtener_tarifario
from plantillas_catalogo import CATALOGO_PLANTILLAS, obtener_nichos_activos, resolver_texto_nicho
from db_leads import registrar_lead, registrar_cotizacion
from services.i18n import IDIOMAS_VALIDOS, obtener_textos

app = Flask(__name__)

# ¿Por qué?: Clave secreta para firmar cookies de sesión (en Render puedes definir SECRET_KEY en Environment Variables).
# ¿Para qué?: Mantener persistentes session['lang'] y session['moneda'] entre todas las rutas de soymonroy.com.
app.secret_key = os.getenv("SECRET_KEY", "soymonroy-i18n-clave-segura-2026")


# =========================================================
# MOTOR GLOBAL DE INTERNACIONALIZACIÓN Y DIVISAS (FASE 0–4)
# =========================================================

def _resolver_moneda_activa(lang_actual):
    """
    ¿Por qué?: Helper central que determina la divisa vigente respetando la independencia entre idioma y moneda.
    ¿Para qué?: Si el usuario eligió una divisa en el selector (moneda_manual=True) la respeta siempre;
    si nunca la ha tocado, sugiere automáticamente la moneda acorde al idioma activo (es->MXN, fr->CAD, en->USD).
    """
    moneda_sesion = session.get("moneda", "").upper()
    if moneda_sesion in MONEDAS_VALIDAS:
        return moneda_sesion
    return moneda_sugerida_por_idioma(lang_actual)


# ¿Por qué?: Decorador @app.before_request que intercepta ?lang= y ?currency= antes de renderizar cualquier vista.
# ¿Para qué?: Soportar enlaces directos comerciales como soymonroy.com/creatupaginaweb?lang=fr¤cy=CAD.
@app.before_request
def capturar_idioma_y_moneda_url():
    lang_url = request.args.get("lang", "").strip().lower()
    if lang_url in IDIOMAS_VALIDOS:
        session["lang"] = lang_url
        # ¿Por qué?: Solo actualizamos la moneda sugerida si el usuario NO fijó manualmente una divisa antes.
        # ¿Para qué?: Dar comodidad en el primer clic sin romper la independencia idioma vs. moneda.
        if not session.get("moneda_manual"):
            session["moneda"] = moneda_sugerida_por_idioma(lang_url)

    moneda_url = request.args.get("currency", "").strip().upper()
    if moneda_url in MONEDAS_VALIDAS:
        session["moneda"] = moneda_url
        session["moneda_manual"] = True


# ¿Por qué?: Decorador @app.context_processor que inyecta idioma, textos, moneda y precios a todas las plantillas.
# ¿Para qué?: Que cualquier vista HTML o parcial acceda a 'lang', 't', 'moneda' y 'precios' sin repetir código en cada ruta.
@app.context_processor
def inyectar_idioma():
    lang_actual, textos = obtener_textos(session.get("lang", "es"))
    moneda_actual = _resolver_moneda_activa(lang_actual)
    return {
        "lang": lang_actual,
        "t": textos,
        "moneda": moneda_actual,
        "precios": obtener_tarifario(moneda_actual, lang_actual),
        "obtener_certificados": lambda rama: obtener_certificados(rama, lang_actual),
        "obtener_proyectos": lambda cat: obtener_proyectos(cat, lang_actual)
    }


# ¿Por qué?: Ruta dedicada para los botones ES | EN | FR de _selector_idioma.html.
# ¿Para qué?: Guardar el idioma en sesión y regresar a la misma vista con protección contra Open Redirect.
@app.route('/idioma/<lang>')
def cambiar_idioma(lang):
    if lang in IDIOMAS_VALIDOS:
        session["lang"] = lang
        if not session.get("moneda_manual"):
            session["moneda"] = moneda_sugerida_por_idioma(lang)

    next_url = request.args.get("next", "")
    if not next_url.startswith("/") or next_url.startswith("//"):
        next_url = url_for("home")

    return redirect(next_url)


# ¿Por qué?: Ruta independiente para los botones MXN | CAD | USD de _selector_moneda.html.
# ¿Para qué?: Permitir que un cliente en Cancún que habla inglés cotice en MXN o un francófono en Canadá cotice en CAD.
@app.route('/moneda/<moneda>')
def cambiar_moneda(moneda):
    codigo = moneda.strip().upper()
    if codigo in MONEDAS_VALIDAS:
        session["moneda"] = codigo
        session["moneda_manual"] = True

    next_url = request.args.get("next", "")
    if not next_url.startswith("/") or next_url.startswith("//"):
        next_url = url_for("creatupaginaweb_index")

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

@app.route('/creatupaginaweb')
def creatupaginaweb_index():
    # ¿Por qué?: Pasamos el idioma activo a obtener_nichos_activos().
    # ¿Para qué?: Pintar tarjetas y variantes traducidas directamente desde plantillas_catalogo.py.
    lang_actual = session.get("lang", "es")
    nichos_activos = obtener_nichos_activos(lang_actual)

    mapa_variantes = {
        nicho["slug"]: {v_slug: v_info["nombre"] for v_slug, v_info in nicho["variantes"].items()}
        for nicho in nichos_activos
    }

    return render_template(
        'creatupaginaweb/index_generador.html',
        nichos_activos=nichos_activos,
        mapa_variantes=mapa_variantes
    )


@app.route('/api/creatupaginaweb/registrar', methods=['POST'])
def api_registrar_lead():
    datos = request.get_json(silent=True) or {}
    lang_actual = session.get("lang", "es")
    moneda_actual = _resolver_moneda_activa(lang_actual)

    # ¿Por qué?: Diccionario ligero de mensajes de validación por idioma dentro del endpoint API.
    # ¿Para qué?: Responder errores claros en el idioma del visitante si falla alguna regla de negocio.
    errores_i18n = {
        "es": {
            "nombre": "Escribe el nombre de tu negocio (mínimo 2 caracteres).",
            "tel": "Ingresa un número de WhatsApp válido (de 10 a 15 dígitos, con lada o código de país).",
            "giro": "Selecciona un giro de negocio disponible.",
            "db": "Tuvimos un detalle temporal al preparar tu muestra. Intenta de nuevo."
        },
        "en": {
            "nombre": "Please enter your business name (at least 2 characters).",
            "tel": "Enter a valid WhatsApp/phone number (10 to 15 digits, including country code if international).",
            "giro": "Please select an available business niche.",
            "db": "We had a temporary hiccup preparing your preview. Please try again."
        },
        "fr": {
            "nombre": "Veuillez indiquer le nom de votre entreprise (au moins 2 caractères).",
            "tel": "Entrez un numéro WhatsApp/téléphone valide (10 à 15 chiffres, avec indicatif pays si international).",
            "giro": "Veuillez sélectionner un secteur d'activité disponible.",
            "db": "Un léger souci technique est survenu. Veuillez réessayer."
        }
    }
    msg = errores_i18n.get(lang_actual, errores_i18n["es"])

    # 1. PROTECCIÓN ANTI-BOTS (HONEYPOT)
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

    # ¿Por qué?: Permitimos que el frontend envíe moneda explícita o caemos a la moneda activa en sesión.
    # ¿Para qué?: Garantizar que el lead se guarde con la divisa exacta que veía en pantalla.
    moneda_req = str(datos.get("moneda_cotizacion", moneda_actual)).strip().upper()
    if moneda_req not in MONEDAS_VALIDAS:
        moneda_req = moneda_actual

    # 3. VALIDACIONES DE NEGOCIO INTERNACIONALES
    if len(nombre_negocio) < 2:
        return jsonify({"ok": False, "error": msg["nombre"]}), 400

    # ¿Por qué?: Ampliamos el rango de 10 dígitos fijos a 10–15 dígitos (estándar internacional E.164).
    # ¿Para qué?: Aceptar teléfonos de México (10 o +52), Canadá/EE. UU. (+1) y clientes globales sin rechazarlos.
    if not (10 <= len(telefono_limpio) <= 15):
        return jsonify({"ok": False, "error": msg["tel"]}), 400

    info_nicho = CATALOGO_PLANTILLAS.get(giro)
    if not info_nicho or not info_nicho.get("activo"):
        return jsonify({"ok": False, "error": msg["giro"]}), 400

    info_variante = info_nicho["variantes"].get(variante)
    if not info_variante or not info_variante.get("activo"):
        variante = "v1"

    # 4. REGISTRO EN POSTGRESQL (CON IDIOMA Y MONEDA)
    try:
        lead_id = registrar_lead(
            nombre_negocio=nombre_negocio,
            giro=giro,
            diseno_variante=variante,
            eslogan=eslogan,
            telefono_raw=telefono_limpio,
            utm_source=utm_source,
            idioma_lead=lang_actual,
            moneda_cotizacion=moneda_req
        )
    except Exception as error:
        app.logger.error(f"Error al registrar lead en PostgreSQL: {error}")
        return jsonify({"ok": False, "error": msg["db"]}), 500

    return jsonify({
        "ok": True,
        "lead_id": lead_id,
        "redirect_url": f"/creatupaginaweb/{giro}/{variante}"
    }), 201


@app.route('/api/creatupaginaweb/cotizar', methods=['POST'])
def api_registrar_cotizacion():
    datos = request.get_json(silent=True) or {}
    lang_actual = session.get("lang", "es")
    moneda_actual = _resolver_moneda_activa(lang_actual)

    lead_id = datos.get("lead_id")
    paquete = str(datos.get("paquete_elegido", "")).strip()
    variante_final = str(datos.get("diseno_variante_cotizacion", "v1")).strip()
    problematicas = str(datos.get("problematicas", "")).strip()[:500]

    # ¿Por qué?: Capturamos la moneda en el momento exacto del clic a WhatsApp.
    # ¿Para qué?: Reflejar fielmente en DBeaver si el cliente cambió de MXN a CAD o USD antes de cotizar.
    moneda_cot = str(datos.get("moneda_cotizacion", moneda_actual)).strip().upper()
    if moneda_cot not in MONEDAS_VALIDAS:
        moneda_cot = moneda_actual

    paquetes_validos = {"esencial_6500", "completo_12500", "medida_24000"}
    if not lead_id or paquete not in paquetes_validos:
        return jsonify({"ok": False, "error": "Datos de cotización incompletos."}), 400

    try:
        registrar_cotizacion(
            lead_id=lead_id,
            paquete_elegido=paquete,
            diseno_variante_cotizacion=variante_final,
            problematicas_negocio=problematicas,
            moneda_cotizacion=moneda_cot
        )
        return jsonify({"ok": True}), 200
    except Exception as error:
        app.logger.error(f"Error al actualizar cotización: {error}")
        return jsonify({"ok": False}), 500


@app.route('/creatupaginaweb/<nicho>')
@app.route('/creatupaginaweb/<nicho>/<variante>')
def mostrar_demo_web(nicho, variante="v1"):
    lang_actual = session.get("lang", "es")

    info_nicho = CATALOGO_PLANTILLAS.get(nicho)
    if not info_nicho or not info_nicho.get("activo"):
        abort(404)

    info_variante = info_nicho["variantes"].get(variante)
    if not info_variante or not info_variante.get("activo"):
        if variante != "v1" and info_nicho["variantes"].get("v1", {}).get("activo"):
            return redirect(url_for("mostrar_demo_web", nicho=nicho, variante="v1"))
        abort(404)

    # ¿Por qué?: Resolvemos los nombres de variantes activas al idioma actual antes de enviarlos a Jinja2.
    # ¿Para qué?: Que la barra flotante (_barra_cotizar.html) muestre textos limpios en ES, EN o FR.
    variantes_activas = {
        k: {
            "nombre": resolver_texto_nicho(v["nombre"], lang_actual),
            "template": v["template"],
            "activo": v["activo"]
        }
        for k, v in info_nicho["variantes"].items()
        if v.get("activo")
    }

    return render_template(
        info_variante["template"],
        nicho_slug=nicho,
        nicho_nombre=resolver_texto_nicho(info_nicho["nombre"], lang_actual),
        variante_slug=variante,
        variante_nombre=resolver_texto_nicho(info_variante["nombre"], lang_actual),
        variantes_activas=variantes_activas
    )


# =========================================================
# CASOS DE ESTUDIO INTERACTIVOS Y LABORATORIOS EN VIVO
# =========================================================

@app.route('/apex-resultados')
def apex_resultados():
    return render_template('apex_resultados.html')


@app.route('/demos')
def ml_demos_hub():
    return render_template('demos.html')


if __name__ == '__main__':
    app.run(debug=True)