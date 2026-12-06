# ==============================================================================
# ARCHIVO: plantillas_catalogo.py
# ¿Por qué?: Centralizamos todos los nichos y variantes visuales en una sola estructura (Registry Pattern).
# ¿Para qué?: Escalar a nuevos nichos o versiones v2/v3 editando solo este archivo, sin tocar app.py ni SQL.
# ==============================================================================

CATALOGO_PLANTILLAS = {
    # --------------------------------------------------------------------------
    # FASE 1 — ACTIVOS EN DICIEMBRE 2026 (PRIORIDAD ALTA PARA OLA DE ENERO)
    # --------------------------------------------------------------------------
    "salud": {
        "orden": 1,                                              # ¿Por qué?: Entero de ordenamiento. ¿Para qué?: Mostrar Salud siempre en posición 1.
        "nombre": "Salud y Consultorios",                        # ¿Por qué?: Nombre legible comercial. ¿Para qué?: Mostrarlo en tarjetas y WhatsApp.
        "subtitulo": "Psicólogos, dentistas, nutriólogos y clínicas",  # ¿Por qué?: Ejemplos concretos. ¿Para qué?: Que el prospecto se identifique al instante.
        "icono": "ph-heartbeat",                                 # ¿Por qué?: Clase de Phosphor Icons ya cargado. ¿Para qué?: Estética uniforme sin emojis planos.
        "activo": True,                                          # ¿Por qué?: Interruptor booleano. ¿Para qué?: Activar/ocultar sin borrar código.
        "variantes": {
            "v1": {
                "nombre": "Clínico Sereno",                      # ¿Por qué?: Etiqueta del estilo visual. ¿Para qué?: Identificar variantes en A/B testing.
                "template": "creatupaginaweb/salud/v1.html",     # ¿Por qué?: Ruta relativa en /templates. ¿Para qué?: Que Jinja2 cargue el HTML exacto.
                "activo": True                                   # ¿Por qué?: Control por variante. ¿Para qué?: Habilitar solo diseños terminados.
            }
            # Mañana, al crear un segundo diseño para salud, solo descomentas este bloque:
            # "v2": {
            #     "nombre": "Consultorio Moderno Dark",
            #     "template": "creatupaginaweb/salud/v2.html",
            #     "activo": True
            # }
        }
    },
    "fitness": {
        "orden": 2,
        "nombre": "Fitness, Estudios y Deporte",
        "subtitulo": "Yoga, indoor cycling, gimnasios y ligas",
        "icono": "ph-barbell",
        "activo": True,
        "variantes": {
            "v1": {
                "nombre": "Estudio Energía",
                "template": "creatupaginaweb/fitness/v1.html",
                "activo": True
            }
        }
    },

    # --------------------------------------------------------------------------
    # FASE 2 — APAGADOS POR REGLA 2 -> 20 (SE ACTIVAN TRAS CONTACTAR 20 LEADS)
    # --------------------------------------------------------------------------
    "moda": {
        "orden": 3,
        "nombre": "Marca de Ropa y Catálogo",
        "subtitulo": "Streetwear, boutiques, joyería y accesorios",
        "icono": "ph-t-shirt",
        "activo": False,                                         # ¿Por qué?: False en Fase 1. ¿Para qué?: Ocultarlo hasta validar Salud y Fitness.
        "variantes": {
            "v1": {
                "nombre": "Editorial Minimal",
                "template": "creatupaginaweb/moda/v1.html",
                "activo": False
            }
        }
    },
    "profesionales": {
        "orden": 4,
        "nombre": "Profesionales y Bienes Raíces",
        "subtitulo": "Inmobiliarias, abogados, contadores y arquitectos",
        "icono": "ph-buildings",
        "activo": False,
        "variantes": {
            "v1": {
                "nombre": "Ejecutivo Sobrio",
                "template": "creatupaginaweb/profesionales/v1.html",
                "activo": False
            }
        }
    },
    "turismo": {
        "orden": 5,
        "nombre": "Turismo y Experiencias",
        "subtitulo": "Tours, traslados privados, yates y hospedaje",
        "icono": "ph-compass",
        "activo": False,
        "variantes": {
            "v1": {
                "nombre": "Caribe Directo",
                "template": "creatupaginaweb/turismo/v1.html",
                "activo": False
            }
        }
    },
    "mascotas": {
        "orden": 6,
        "nombre": "Mascotas y Veterinarias",
        "subtitulo": "Estéticas caninas, clínicas y hoteles pet",
        "icono": "ph-paw-print",
        "activo": False,
        "variantes": {
            "v1": {
                "nombre": "Cálido Amigable",
                "template": "creatupaginaweb/mascotas/v1.html",
                "activo": False
            }
        }
    }
}


def obtener_nichos_activos():
    """
    ¿Por qué?: Creamos una función auxiliar de lectura filtrada y ordenada.
    ¿Para qué?: Entregar a la portada solo los nichos encendidos, ordenados por prioridad, junto con sus variantes activas.
    """
    nichos_filtrados = []                                        # ¿Por qué?: Lista vacía inicial. ¿Para qué?: Acumular diccionarios listos para Jinja2.

    for slug, datos in CATALOGO_PLANTILLAS.items():              # ¿Por qué?: Recorremos cada nicho del diccionario maestro. ¿Para qué?: Inspeccionar su bandera 'activo'.
        if not datos.get("activo"):                              # ¿Por qué?: Validación rápida. ¿Para qué?: Saltar cualquier giro apagado en Fase 1.
            continue

        # ¿Por qué?: Comprensión de diccionario sobre 'variantes'.
        # ¿Para qué?: Filtrar únicamente las versiones visuales encendidas (v1, v2...) de este nicho.
        variantes_activas = {
            v_slug: v_info
            for v_slug, v_info in datos.get("variantes", {}).items()
            if v_info.get("activo")
        }

        if variantes_activas:                                    # ¿Por qué?: Verificamos que exista al menos una variante activa. ¿Para qué?: Evitar tarjetas que lleven a 404.
            nichos_filtrados.append({
                "slug": slug,                                    # Clave URL limpia (ej. 'salud')
                "orden": datos.get("orden", 99),                 # Prioridad visual
                "nombre": datos["nombre"],                       # Título de la tarjeta
                "subtitulo": datos["subtitulo"],                 # Descripción corta
                "icono": datos.get("icono", "ph-layout"),        # Ícono Phosphor
                "variantes": variantes_activas                   # Variantes listas para el selector dinámico
            })

    # ¿Por qué?: Ordenamos la lista por la llave 'orden' ascendente.
    # ¿Para qué?: Garantizar el orden estratégico (1. Salud, 2. Fitness...) independientemente del orden de inserción.
    nichos_filtrados.sort(key=lambda item: item["orden"])
    return nichos_filtrados