// ==============================================================================
// ARCHIVO: static/js/generador_form.js
// ¿Por qué?: Controla la interacción del formulario de /creatupaginaweb.
// ¿Para qué?: Validar inputs, detectar ?utm_source=, enviar POST a Flask, guardar sessionStorage y redirigir a la demo.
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

    // ¿Por qué?: Leemos el JSON de variantes inyectado por Jinja2 en index_generador.html.
    // ¿Para qué?: Saber en tiempo real si el nicho seleccionado tiene 1 o múltiples diseños activos (v1, v2...).
    const scriptVariantes = document.getElementById("datos-variantes");
    const mapaVariantes = scriptVariantes ? JSON.parse(scriptVariantes.textContent) : {};

    // ¿Por qué?: Extraemos el parámetro ?utm_source= de la URL actual (ej. ?utm_source=instagram).
    // ¿Para qué?: Registrar en PostgreSQL qué red social o campaña generó cada prospecto.
    const paramsUrl = new URLSearchParams(window.location.search);
    const utmSource = paramsUrl.get("utm_source") || "organico";

    // --------------------------------------------------------------------------
    // 2. FUNCIÓN PARA ACTUALIZAR EL SELECTOR DE VARIANTES (v1 / v2)
    // --------------------------------------------------------------------------
    const actualizarSelectorVariantes = (slugNicho) => {
        const variantes = mapaVariantes[slugNicho] || {};
        const claves = Object.keys(variantes);

        // ¿Por qué?: Limpiamos las opciones anteriores usando textContent vacío.
        // ¿Para qué?: Evitar acumulación de <option> al cambiar entre nichos.
        selectVariante.textContent = "";

        // ¿Por qué?: Creamos cada <option> de forma segura con document.createElement y textContent.
        // ¿Para qué?: Respetar RNF-04 (cero uso de innerHTML).
        claves.forEach((vSlug) => {
            const opt = document.createElement("option");
            opt.value = vSlug;
            opt.textContent = `${variantes[vSlug]} (${vSlug.toUpperCase()})`;
            selectVariante.appendChild(opt);
        });

        // ¿Por qué?: Mostramos el selector únicamente si el nicho tiene 2 o más variantes activas.
        // ¿Para qué?: Mantener el formulario ultrarrápido mientras exista un solo diseño, y volverlo multi-estilo automáticamente cuando exista v2.
        bloqueVariante.style.display = claves.length > 1 ? "block" : "none";
    };

    // --------------------------------------------------------------------------
    // 3. INTERACCIÓN VISUAL DE TARJETAS DE NICHO Y CONTADOR DE CARACTERES
    // --------------------------------------------------------------------------
    tarjetasNicho.forEach((tarjeta) => {
        const radio = tarjeta.querySelector('input[type="radio"]');
        if (!radio) return;

        // Inicializamos variantes con el nicho que viene seleccionado por defecto
        if (radio.checked) {
            actualizarSelectorVariantes(radio.value);
        }

        // ¿Por qué?: Escuchamos 'change' en cada radio button.
        // ¿Para qué?: Iluminar en amarillo únicamente la tarjeta activa y refrescar sus variantes.
        radio.addEventListener("change", () => {
            tarjetasNicho.forEach((t) => t.classList.remove("selected"));
            tarjeta.classList.add("selected");
            actualizarSelectorVariantes(radio.value);
        });
    });

    // ¿Por qué?: Actualizamos el contador en vivo mientras escribe el eslogan.
    // ¿Para qué?: Guiar al usuario dentro del límite de 120 caracteres para que su portada luzca equilibrada.
    inputEslogan.addEventListener("input", () => {
        contadorEslogan.textContent = `${inputEslogan.value.length} / 120`;
    });

    // --------------------------------------------------------------------------
    // 4. UTILIDADES DE ERROR Y ESTADO DE CARGA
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
        e.preventDefault();                                      // ¿Por qué?: Evitamos recarga clásica de HTML. ¿Para qué?: Enviar JSON asíncrono con fetch().
        ocultarError();

        const radioActivo = form.querySelector('input[name="giro"]:checked');
        const giro = radioActivo ? radioActivo.value : "";
        const variante = selectVariante.value || "v1";
        const nombreNegocio = inputNombre.value.trim();
        const eslogan = inputEslogan.value.trim();
        // ¿Por qué?: Limpiamos espacios o guiones del teléfono antes de validar.
        // ¿Para qué?: Aceptar formatos como "998 123 4567" o "998-123-4567" sin rechazar al usuario.
        const telefonoLimpio = inputTelefono.value.replace(/\D/g, "");

        // Validaciones front-end rápidas
        if (!giro) {
            mostrarError("Por favor selecciona el giro de tu negocio.");
            return;
        }
        if (nombreNegocio.length < 2) {
            mostrarError("Escribe el nombre de tu negocio para personalizar tu página.");
            inputNombre.focus();
            return;
        }
        if (telefonoLimpio.length !== 10) {
            mostrarError("Ingresa tu número de WhatsApp a 10 dígitos (sin +52 ni espacios extra).");
            inputTelefono.focus();
            return;
        }

        // ¿Por qué?: Deshabilitamos el botón y cambiamos el texto a estado de carga.
        // ¿Para qué?: Evitar doble envío y amortiguar visualmente un posible Cold Start del plan gratuito de Render.
        btnGenerar.disabled = true;
        const spanBtn = btnGenerar.querySelector("span");
        const textoOriginal = spanBtn.textContent;
        spanBtn.textContent = "Generando tu diseño...";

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
                    sitio_actual_hp: inputHoneypot ? inputHoneypot.value : ""
                })
            });

            const data = await respuesta.json();

            if (!respuesta.ok || !data.ok) {
                mostrarError(data.error || "No pudimos generar tu muestra. Intenta nuevamente.");
                btnGenerar.disabled = false;
                spanBtn.textContent = textoOriginal;
                return;
            }

            // ¿Por qué?: Guardamos los datos en sessionStorage (memoria efímera de la pestaña).
            // ¿Para qué?: Que demo_loader.js personalice la plantilla en vivo (y mantenga los datos al cambiar entre v1 y v2) sin escribir archivos en disco.
            const perfilDemo = {
                lead_id: data.lead_id,
                nombre_negocio: nombreNegocio,
                eslogan: eslogan,
                telefono: telefonoLimpio,
                giro: giro,
                diseno_variante: variante
            };
            sessionStorage.setItem("soymonroy_demo_data", JSON.stringify(perfilDemo));

            // ¿Por qué?: Disparamos evento personalizado a GA4 si gtag está activo.
            // ¿Para qué?: Medir cuántas demos se generan por nicho también desde Google Analytics.
            if (typeof gtag === "function") {
                gtag("event", "generar_demo_web", {
                    event_category: "creatupaginaweb",
                    event_label: `${giro}_${variante}`
                });
            }

            // ¿Por qué?: Redirigimos a la URL exacta que devolvió Flask (ej. /creatupaginaweb/salud/v1).
            // ¿Para qué?: Mostrar inmediatamente al prospecto su vista previa personalizada.
            window.location.href = data.redirect_url;

        } catch (err) {
            mostrarError("Sin conexión con el servidor. Verifica tu internet e intenta de nuevo.");
            btnGenerar.disabled = false;
            spanBtn.textContent = textoOriginal;
        }
    });
});