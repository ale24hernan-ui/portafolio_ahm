// ==============================================================================
// ARCHIVO: static/js/demo_loader.js
// ¿Por qué?: Centralizamos la personalización en vivo, el modal de cotización y el tracking de conversión.
// ¿Para qué?: Servir a Salud, Fitness y todos los nichos futuros sin repetir lógica JavaScript.
// ==============================================================================

document.addEventListener("DOMContentLoaded", () => {
    // 1. LEEMOS LOS DATOS DEL CLIENTE DESDE sessionStorage (CON FALLBACK SEGURO)
    // ¿Por qué?: Usamos try/catch al parsear JSON.
    // ¿Para qué?: Evitar que datos corruptos o vacíos rompan la vista si alguien entra directo desde un enlace del portafolio.
    let datosDemo = {};
    try {
        datosDemo = JSON.parse(sessionStorage.getItem("soymonroy_demo_data") || "{}");
    } catch (e) {
        datosDemo = {};
    }

    const nombreNegocio = (datosDemo.nombre_negocio || "").trim();
    const eslogan = (datosDemo.eslogan || "").trim();
    const telefonoCliente = (datosDemo.telefono || "").replace(/\D/g, "");
    const leadId = datosDemo.lead_id || null;

    // --------------------------------------------------------------------------
    // 2. INYECCIÓN SEGURA DE TEXTOS EN LA PLANTILLA (ESTRICTO .textContent - RNF-04)
    // --------------------------------------------------------------------------
    // ¿Por qué?: Buscamos todos los elementos marcados con data-demo="nombre".
    // ¿Para qué?: Personalizar logo, título Hero y footer únicamente si el cliente escribió un nombre (si no, queda el texto profesional por defecto).
    if (nombreNegocio) {
        document.querySelectorAll('[data-demo="nombre"]').forEach((el) => {
            el.textContent = nombreNegocio;
        });
        document.title = `${nombreNegocio} | Vista Previa Web`;
    }

    // ¿Por qué?: Inyectamos el eslogan en los elementos con data-demo="eslogan".
    // ¿Para qué?: Reflejar la propuesta de valor real del negocio en su portada sin riesgo de XSS.
    if (eslogan) {
        document.querySelectorAll('[data-demo="eslogan"]').forEach((el) => {
            el.textContent = eslogan;
        });
    }

    // ¿Por qué?: Actualizamos los botones de contacto propios de la demo (data-demo-wa).
    // ¿Para qué?: Que el prospecto pruebe cómo sus propios clientes le escribirían a su WhatsApp desde la página.
    if (telefonoCliente.length === 10) {
        const textoDemo = encodeURIComponent(
            `Hola ${nombreNegocio || ""}, vi su página web y me gustaría agendar una cita.`
        );
        const urlWaCliente = `https://wa.me/521${telefonoCliente}?text=${textoDemo}`;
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

    // ¿Por qué?: Cerramos el modal si el usuario hace clic en el fondo oscuro fuera de la caja.
    // ¿Para qué?: Cumplir con el comportamiento intuitivo esperado en celular y computadora.
    overlay.addEventListener("click", (e) => {
        if (e.target === overlay) cerrarModal();
    });

    // ¿Por qué?: Resaltamos en amarillo la tarjeta del paquete seleccionado.
    // ¿Para qué?: Dar claridad visual inmediata sobre qué opción enviará a WhatsApp.
    opcionesPkg.forEach((label) => {
        const radio = label.querySelector('input[type="radio"]');
        if (!radio) return;
        radio.addEventListener("change", () => {
            opcionesPkg.forEach((l) => l.classList.remove("selected"));
            label.classList.add("selected");
        });
    });

    // --------------------------------------------------------------------------
    // 4. CONVERSIÓN: TRACKING SQL (/cotizar) + GA4 + WHATSAPP PRELLENADO
    // --------------------------------------------------------------------------
    if (btnEnviarWa) {
        btnEnviarWa.addEventListener("click", async () => {
            const radioSel = overlay.querySelector('input[name="cw_paquete"]:checked');
            const paqueteCodigo = radioSel ? radioSel.value : "esencial_6500";
            const paqueteLabel = radioSel ? radioSel.dataset.label : "1. Página Esencial ($6,500 MXN)";

            // ¿Por qué?: Leemos el textarea de problemáticas y limpiamos espacios sobrantes.
            // ¿Para qué?: Capturar el texto libre del bloque Dale Carnegie (limitado a 500 caracteres).
            const inputProblematicas = document.getElementById("cw-problematicas");
            const problematicasTexto = inputProblematicas
                ? inputProblematicas.value.trim().slice(0, 500)
                : "";

            const nichoNombre = barra.dataset.nichoNombre || "Página Web";
            const varianteSlug = barra.dataset.varianteSlug || "v1";
            const varianteNombre = barra.dataset.varianteNombre || "Diseño v1";
            const waAlejandro = barra.dataset.waAlejandro || "5219987671050";

            // 1. Disparamos evento personalizado en Google Analytics 4
            if (typeof gtag === "function") {
                gtag("event", "clic_cotizar_whatsapp", {
                    event_category: "creatupaginaweb",
                    event_label: `${barra.dataset.nichoSlug}_${varianteSlug}_${paqueteCodigo}`
                });
            }

            // 2. Registramos la intención de compra + problemáticas en PostgreSQL (Neon)
            // ¿Por qué?: Agregamos la clave 'problematicas' al JSON enviado a /api/creatupaginaweb/cotizar.
            // ¿Para qué?: Que app.py y db_leads.py guarden el texto en la columna problematicas_negocio.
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
                            problematicas: problematicasTexto
                        })
                    });
                } catch (err) {
                    // Nunca bloqueamos la apertura de WhatsApp por un error de telemetría
                }
            }

            // 3. Armamos el mensaje oficial prellenado del Plan de Batalla
            const lineasMensaje = [
                "Hola Alejandro, acabo de crear la muestra de mi página web en soymonroy.com/creatupaginaweb y me interesa cotizar:",
                `• Negocio: ${nombreNegocio || "Mi negocio"}`,
                `• Nicho y diseño probado: ${nichoNombre} — ${varianteNombre} (${varianteSlug})`,
                `• Eslogan: ${eslogan || "Por definir"}`,
                `• Paquete elegido: ${paqueteLabel}`
            ];

            // ¿Por qué?: Insertamos la línea de problemáticas solo si el cliente escribió algo.
            // ¿Para qué?: Evitar que aparezca una línea vacía en WhatsApp cuando decidan dejar el campo opcional en blanco.
            if (problematicasTexto) {
                lineasMensaje.push(`• Problemáticas a solucionar: ${problematicasTexto}`);
            }

            lineasMensaje.push("¿Cuáles son los siguientes pasos para arrancar?");

            const urlWhatsApp = `https://wa.me/${waAlejandro}?text=${encodeURIComponent(lineasMensaje.join("\n"))}`;
            window.open(urlWhatsApp, "_blank", "noopener,noreferrer");
            cerrarModal();
        });
    }
});