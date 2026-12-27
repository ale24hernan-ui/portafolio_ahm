// ==============================================================================
// ARCHIVO: static/js/generador_form.js
// ¿Por qué?: Controla la interacción del formulario de /creatupaginaweb en ES, EN y FR.
// ¿Para qué?: Validar teléfonos internacionales (10–15 dígitos), enviar moneda activa a Flask y redirigir a la demo.
// ==============================================================================

document.addEventListener("DOMContentLoaded", () => {
  // 1. REFERENCIAS A ELEMENTOS DEL DOM
  const form = document.getElementById("form-generador-web");
  const inputNombre = document.getElementById("nombre_negocio");
  const inputEslogan = document.getElementById("eslogan");
  const inputTelefono = document.getElementById("telefono");
  const inputHoneypot = document.getElementById("sitio_actual_hp");
  const contadorEslogan = document.getElementById("contador-eslogan");
  const bloqueVariante = document.getElementById("bloque-variante");
  const selectVariante = document.getElementById("diseno_variante");
  const errorBox = document.getElementById("form-error");
  const btnGenerar = document.getElementById("btn-generar");
  const tarjetasNicho = document.querySelectorAll(".cw-nicho-card");

  // ¿Por qué?: Leemos el JSON de variantes y el bloque i18n/moneda inyectados por Flask.
  // ¿Para qué?: Mantener los scripts estáticos desacoplados del idioma y con respaldo seguro en español.
  const scriptVariantes = document.getElementById("datos-variantes");
  const mapaVariantes = scriptVariantes ? JSON.parse(scriptVariantes.textContent) : {};

  const scriptI18n = document.getElementById("datos-cw-i18n");
  const cwConfig = scriptI18n ? JSON.parse(scriptI18n.textContent) : {};
  const monedaActiva = cwConfig.moneda || "MXN";
  const msg = Object.assign(
    {
      err_giro: "Por favor selecciona el giro de tu negocio.",
      err_nombre: "Escribe el nombre de tu negocio para personalizar tu página.",
      err_tel: "Ingresa un número de WhatsApp válido (de 10 a 15 dígitos).",
      btn_loading: "Generando tu diseño...",
      err_generico: "No pudimos generar tu muestra. Intenta nuevamente.",
      err_red: "Sin conexión con el servidor. Verifica tu internet e intenta de nuevo."
    },
    cwConfig.js || {}
  );

  // ¿Por qué?: Capturamos ?utm_source= de la URL para atribución de campañas en PostgreSQL.
  // ¿Para qué?: Medir qué red social o anuncio trae prospectos de México y Canadá.
  const paramsUrl = new URLSearchParams(window.location.search);
  const utmSource = paramsUrl.get("utm_source") || "organico";

  // --------------------------------------------------------------------------
  // 2. ACTUALIZAR SELECTOR DE VARIANTES (v1 / v2)
  // --------------------------------------------------------------------------
  const actualizarSelectorVariantes = (slugNicho) => {
    const variantes = mapaVariantes[slugNicho] || {};
    const claves = Object.keys(variantes);

    selectVariante.textContent = "";
    claves.forEach((vSlug) => {
      const opt = document.createElement("option");
      opt.value = vSlug;
      opt.textContent = `${variantes[vSlug]} (${vSlug.toUpperCase()})`;
      selectVariante.appendChild(opt);
    });

    bloqueVariante.style.display = claves.length > 1 ? "block" : "none";
  };

  // --------------------------------------------------------------------------
  // 3. INTERACCIÓN DE TARJETAS DE NICHO Y CONTADOR DE CARACTERES
  // --------------------------------------------------------------------------
  tarjetasNicho.forEach((tarjeta) => {
    const radio = tarjeta.querySelector('input[type="radio"]');
    if (!radio) return;

    if (radio.checked) actualizarSelectorVariantes(radio.value);

    radio.addEventListener("change", () => {
      tarjetasNicho.forEach((t) => t.classList.remove("selected"));
      tarjeta.classList.add("selected");
      actualizarSelectorVariantes(radio.value);
    });
  });

  inputEslogan.addEventListener("input", () => {
    contadorEslogan.textContent = `${inputEslogan.value.length} / 120`;
  });

  // --------------------------------------------------------------------------
  // 4. UTILIDADES DE ERROR
  // --------------------------------------------------------------------------
  const mostrarError = (mensaje) => {
    errorBox.textContent = mensaje;
    errorBox.style.display = "block";
  };

  const ocultarError = () => {
    errorBox.textContent = "";
    errorBox.style.display = "none";
  };

  // --------------------------------------------------------------------------
  // 5. ENVÍO DEL FORMULARIO -> POST FLASK -> SESSIONSTORAGE -> REDIRECCIÓN
  // --------------------------------------------------------------------------
  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    ocultarError();

    const radioActivo = form.querySelector('input[name="giro"]:checked');
    const giro = radioActivo ? radioActivo.value : "";
    const variante = selectVariante.value || "v1";
    const nombreNegocio = inputNombre.value.trim();
    const eslogan = inputEslogan.value.trim();

    // ¿Por qué?: Eliminamos símbolos (+, -, espacios, paréntesis) antes de medir longitud.
    // ¿Para qué?: Aceptar formatos naturales como "+1 (514) 123-4567" o "998 123 4567".
    const telefonoLimpio = inputTelefono.value.replace(/\D/g, "");

    if (!giro) {
      mostrarError(msg.err_giro);
      return;
    }
    if (nombreNegocio.length < 2) {
      mostrarError(msg.err_nombre);
      inputNombre.focus();
      return;
    }
    // ¿Por qué?: Validación internacional de 10 a 15 dígitos (coincide con app.py y estándar E.164).
    // ¿Para qué?: No bloquear prospectos de Canadá (+1) ni de otros países.
    if (telefonoLimpio.length < 10 || telefonoLimpio.length > 15) {
      mostrarError(msg.err_tel);
      inputTelefono.focus();
      return;
    }

    btnGenerar.disabled = true;
    const spanBtn = btnGenerar.querySelector("span");
    const textoOriginal = spanBtn.textContent;
    spanBtn.textContent = msg.btn_loading;

    try {
      const respuesta = await fetch("/api/creatupaginaweb/registrar", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          nombre_negocio: nombreNegocio,
          giro: giro,
          diseno_variante: variante,
          eslogan: eslogan,
          telefono: telefonoLimpio,
          utm_source: utmSource,
          moneda_cotizacion: monedaActiva,
          sitio_actual_hp: inputHoneypot ? inputHoneypot.value : ""
        })
      });

      const data = await respuesta.json();

      if (!respuesta.ok || !data.ok) {
        mostrarError(data.error || msg.err_generico);
        btnGenerar.disabled = false;
        spanBtn.textContent = textoOriginal;
        return;
      }

      const perfilDemo = {
        lead_id: data.lead_id,
        nombre_negocio: nombreNegocio,
        eslogan: eslogan,
        telefono: telefonoLimpio,
        giro: giro,
        diseno_variante: variante
      };
      sessionStorage.setItem("soymonroy_demo_data", JSON.stringify(perfilDemo));

      if (typeof gtag === "function") {
        gtag("event", "generar_demo_web", {
          event_category: "creatupaginaweb",
          event_label: `${giro}_${variante}_${monedaActiva}`
        });
      }

      window.location.href = data.redirect_url;
    } catch (err) {
      mostrarError(msg.err_red);
      btnGenerar.disabled = false;
      spanBtn.textContent = textoOriginal;
    }
  });
});