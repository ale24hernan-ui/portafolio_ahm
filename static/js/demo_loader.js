// ==============================================================================
// ARCHIVO: static/js/demo_loader.js
// ¿Por qué?: Personaliza en vivo la demo web, gestiona el modal multi-divisa y dispara el tracking a Neon y WhatsApp.
// ¿Para qué?: Funcionar de manera uniforme en Salud, Fitness y futuros nichos en ES, EN y FR con MXN/CAD/USD.
// ==============================================================================

document.addEventListener("DOMContentLoaded", () => {
  // 1. LEEMOS DATOS DEL PROSPECTO DESDE sessionStorage + TEXTOS i18n DESDE _barra_cotizar.html
  let datosDemo = {};
  try {
    datosDemo = JSON.parse(sessionStorage.getItem("soymonroy_demo_data") || "{}");
  } catch (e) {
    datosDemo = {};
  }

  const scriptI18n = document.getElementById("datos-demo-i18n");
  const cfg = scriptI18n ? JSON.parse(scriptI18n.textContent) : {};
  const langActual = cfg.lang || "es";
  const monedaConfig = cfg.moneda || "MXN";
  const txt = Object.assign(
    {
      title_suffix: "Vista Previa Web",
      wa_demo_tpl: "Hola {negocio}, vi su página web y me gustaría agendar una cita.",
      wa_intro: "Hola Alejandro, acabo de crear la muestra de mi página web en soymonroy.com/creatupaginaweb y me interesa cotizar:",
      wa_negocio_lbl: "• Negocio:",
      wa_negocio_default: "Mi negocio",
      wa_nicho_lbl: "• Nicho y diseño probado:",
      wa_eslogan_lbl: "• Eslogan:",
      wa_eslogan_default: "Por definir",
      wa_paquete_lbl: "• Paquete elegido:",
      wa_moneda_lbl: "• Moneda de cotización:",
      wa_prob_lbl: "• Problemáticas a solucionar:",
      wa_cierre: "¿Cuáles son los siguientes pasos para arrancar?"
    },
    cfg.js || {}
  );

  const nombreNegocio = (datosDemo.nombre_negocio || "").trim();
  const eslogan = (datosDemo.eslogan || "").trim();
  const telefonoCliente = (datosDemo.telefono || "").replace(/\D/g, "");
  const leadId = datosDemo.lead_id || null;

  // --------------------------------------------------------------------------
  // 2. INYECCIÓN SEGURA DE TEXTOS EN LA PLANTILLA (ESTRICTO .textContent)
  // --------------------------------------------------------------------------
  if (nombreNegocio) {
    document.querySelectorAll('[data-demo="nombre"]').forEach((el) => {
      el.textContent = nombreNegocio;
    });
    document.title = `${nombreNegocio} | ${txt.title_suffix}`;
  }

  if (eslogan) {
    document.querySelectorAll('[data-demo="eslogan"]').forEach((el) => {
      el.textContent = eslogan;
    });
  }

  // ¿Por qué?: Armamos el número wa.me soportando tanto 10 dígitos (MX o Norteamérica) como prefijos internacionales (11–15 dígitos).
  // ¿Para qué?: Que los botones de prueba dentro de la plantilla abran correctamente WhatsApp en México y Canadá.
  if (telefonoCliente.length >= 10 && telefonoCliente.length <= 15) {
    let numeroWaDemo = telefonoCliente;
    if (telefonoCliente.length === 10) {
      numeroWaDemo = (monedaConfig === "CAD" || monedaConfig === "USD")
        ? `1${telefonoCliente}`
        : `521${telefonoCliente}`;
    }

    const textoDemo = encodeURIComponent(
      txt.wa_demo_tpl.replace("{negocio}", nombreNegocio || "")
    );
    const urlWaCliente = `https://wa.me/${numeroWaDemo}?text=${textoDemo}`;
    document.querySelectorAll("[data-demo-wa]").forEach((enlace) => {
      enlace.href = urlWaCliente;
    });
    document.querySelectorAll('[data-demo="telefono"]').forEach((el) => {
      el.textContent = telefonoCliente;
    });
  }

  // --------------------------------------------------------------------------
  // 3. LÓGICA DE LA BARRA FLOTANTE Y EL MODAL DE 3 PAQUETES
  // --------------------------------------------------------------------------
  const barra = document.getElementById("cw-demo-bar");
  const overlay = document.getElementById("cw-modal-overlay");
  const btnAbrir = document.getElementById("cw-btn-abrir-modal");
  const btnCerrar = document.getElementById("cw-btn-cerrar-modal");
  const btnEnviarWa = document.getElementById("cw-btn-enviar-wa");
  const opcionesPkg = document.querySelectorAll(".cw-pkg-option");

  if (!barra || !overlay) return;

  const abrirModal = () => {
    overlay.classList.add("open");
    overlay.setAttribute("aria-hidden", "false");
  };

  const cerrarModal = () => {
    overlay.classList.remove("open");
    overlay.setAttribute("aria-hidden", "true");
  };

  if (btnAbrir) btnAbrir.addEventListener("click", abrirModal);
  if (btnCerrar) btnCerrar.addEventListener("click", cerrarModal);

  overlay.addEventListener("click", (e) => {
    if (e.target === overlay) cerrarModal();
  });

  opcionesPkg.forEach((label) => {
    const radio = label.querySelector('input[type="radio"]');
    if (!radio) return;
    radio.addEventListener("change", () => {
      opcionesPkg.forEach((l) => l.classList.remove("selected"));
      label.classList.add("selected");
    });
  });

  // --------------------------------------------------------------------------
  // 4. CONVERSIÓN UNIFICADA: TRACKING SQL (/cotizar) + GA4 + WHATSAPP / EMAIL
  // --------------------------------------------------------------------------
  // ¿Por qué?: Capturamos también el nuevo botón de cotización por correo corporativo.
  // ¿Para qué?: Que tanto WhatsApp como Email registren paquete, moneda y problemáticas en Neon PostgreSQL.
  const btnEnviarEmail = document.getElementById("cw-btn-enviar-email");

  // ¿Por qué?: Extraemos una función auxiliar única (principio DRY: Don't Repeat Yourself).
  // ¿Para qué?: Evitar duplicar la lectura del formulario, el fetch a PostgreSQL y el armado del mensaje.
  const procesarCotizacion = (canal) => {
    // 1. Leemos el paquete seleccionado y el texto consultivo Dale Carnegie
    const radioSel = overlay.querySelector('input[name="cw_paquete"]:checked');
    const paqueteCodigo = radioSel ? radioSel.value : "esencial_6500";
    const paqueteLabel = radioSel ? radioSel.dataset.label : "1. Página Esencial";

    const inputProblematicas = document.getElementById("cw-problematicas");
    const problematicasTexto = inputProblematicas
      ? inputProblematicas.value.trim().slice(0, 500)
      : "";

    const nichoNombre = barra.dataset.nichoNombre || "Web";
    const varianteSlug = barra.dataset.varianteSlug || "v1";
    const varianteNombre = barra.dataset.varianteNombre || "v1";
    const monedaActual = barra.dataset.moneda || monedaConfig;
    const waAlejandro = barra.dataset.waAlejandro || "5219987671050";

    // 2. Evento personalizado en GA4 diferenciando canal ('clic_cotizar_whatsapp' vs 'clic_cotizar_email')
    if (typeof gtag === "function") {
      gtag("event", canal === "email" ? "clic_cotizar_email" : "clic_cotizar_whatsapp", {
        event_category: "creatupaginaweb",
        event_label: `${barra.dataset.nichoSlug}_${varianteSlug}_${paqueteCodigo}_${monedaActual}_${langActual}`
      });
    }

    // 3. Registro asíncrono en PostgreSQL (Neon) con keepalive: true para no perder el dato al abrir la app
    if (leadId) {
      try {
        fetch("/api/creatupaginaweb/cotizar", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          keepalive: true,
          body: JSON.stringify({
            lead_id: leadId,
            paquete_elegido: paqueteCodigo,
            diseno_variante_cotizacion: varianteSlug,
            problematicas: problematicasTexto,
            moneda_cotizacion: monedaActual
          })
        });
      } catch (err) {
        // Nunca bloqueamos el contacto con el cliente por un fallo temporal de telemetría
      }
    }

    // 4. Armamos el resumen estructurado en el idioma y moneda activos
    const negocioFinal = nombreNegocio || txt.wa_negocio_default;
    const lineasMensaje = [
      txt.wa_intro,
      `${txt.wa_negocio_lbl} ${negocioFinal}`,
      `${txt.wa_nicho_lbl} ${nichoNombre} — ${varianteNombre} (${varianteSlug})`,
      `${txt.wa_eslogan_lbl} ${eslogan || txt.wa_eslogan_default}`,
      `${txt.wa_paquete_lbl} ${paqueteLabel}`,
      `${txt.wa_moneda_lbl} ${monedaActual}`
    ];

    if (problematicasTexto) {
      lineasMensaje.push(`${txt.wa_prob_lbl} ${problematicasTexto}`);
    }

    lineasMensaje.push(txt.wa_cierre);
    const cuerpoTexto = lineasMensaje.join("\n");

    // 5. Despachamos al canal elegido por el prospecto
    if (canal === "email") {
      const asuntoTpl = txt.email_subject_tpl || "Cotización Web SoyMonroy — {negocio} ({paquete})";
      const asunto = asuntoTpl
        .replace("{negocio}", negocioFinal)
        .replace("{paquete}", paqueteLabel);
      const urlMailto = `mailto:alejandro@soymonroy.com?subject=${encodeURIComponent(asunto)}&body=${encodeURIComponent(cuerpoTexto)}`;
      window.location.href = urlMailto;
    } else {
      const urlWhatsApp = `https://wa.me/${waAlejandro}?text=${encodeURIComponent(cuerpoTexto)}`;
      window.open(urlWhatsApp, "_blank", "noopener,noreferrer");
    }

    cerrarModal();
  };

  // ¿Por qué?: Conectamos ambos botones a la misma función cambiando únicamente el parámetro de canal.
  // ¿Para qué?: Mantener el código limpio, fácil de auditar y listo para futuros canales.
  if (btnEnviarWa) {
    btnEnviarWa.addEventListener("click", () => procesarCotizacion("whatsapp"));
  }
  if (btnEnviarEmail) {
    btnEnviarEmail.addEventListener("click", () => procesarCotizacion("email"));
  }
});