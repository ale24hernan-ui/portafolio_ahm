# ==============================================================================
# ARCHIVO: plantillas_catalogo.py
# ¿Por qué?: Centralizamos todos los nichos y variantes visuales en un solo registro trilingüe (Registry Pattern).
# ¿Para qué?: Escalar a nuevos nichos o versiones v2/v3 en ES/EN/FR editando únicamente este archivo.
# ==============================================================================

CATALOGO_PLANTILLAS = {
    # --------------------------------------------------------------------------
    # FASE 1 — ACTIVOS (PRIORIDAD ALTA)
    # --------------------------------------------------------------------------
    "salud": {
        "orden": 1,
        "nombre": {
            "es": "Salud y Consultorios",
            "en": "Health & Private Clinics",
            "fr": "Santé & Cliniques Privées"
        },
        "subtitulo": {
            "es": "Psicólogos, dentistas, nutriólogos y clínicas",
            "en": "Psychologists, dentists, nutritionists & clinics",
            "fr": "Psychologues, dentistes, nutritionnistes et cliniques"
        },
        "icono": "ph-heartbeat",
        "activo": True,
        "variantes": {
            "v1": {
                "nombre": {
                    "es": "Clínico Sereno",
                    "en": "Serene Clinic",
                    "fr": "Clinique Sereine"
                },
                "template": "creatupaginaweb/salud/v1.html",
                "activo": True
            }
        }
    },
    "fitness": {
        "orden": 2,
        "nombre": {
            "es": "Fitness, Estudios y Deporte",
            "en": "Fitness, Studios & Sports",
            "fr": "Fitness, Studios & Sport"
        },
        "subtitulo": {
            "es": "Yoga, indoor cycling, gimnasios y ligas",
            "en": "Yoga, indoor cycling, gyms & sports clubs",
            "fr": "Yoga, cycling indoor, gyms et clubs sportifs"
        },
        "icono": "ph-barbell",
        "activo": True,
        "variantes": {
            "v1": {
                "nombre": {
                    "es": "Estudio Energía",
                    "en": "Energy Studio",
                    "fr": "Studio Énergie"
                },
                "template": "creatupaginaweb/fitness/v1.html",
                "activo": True
            }
        }
    },

    # --------------------------------------------------------------------------
    # FASE 2 — APAGADOS POR REGLA 2 -> 20 (LISTOS EN 3 IDIOMAS AL ENCENDERLOS)
    # --------------------------------------------------------------------------
    "moda": {
        "orden": 3,
        "nombre": {
            "es": "Marca de Ropa y Catálogo",
            "en": "Apparel Brand & Catalog",
            "fr": "Marque de Vêtements & Catalogue"
        },
        "subtitulo": {
            "es": "Streetwear, boutiques, joyería y accesorios",
            "en": "Streetwear, boutiques, jewelry & accessories",
            "fr": "Streetwear, boutiques, bijoux et accessoires"
        },
        "icono": "ph-t-shirt",
        "activo": False,
        "variantes": {
            "v1": {
                "nombre": {
                    "es": "Editorial Minimal",
                    "en": "Minimal Editorial",
                    "fr": "Éditorial Minimal"
                },
                "template": "creatupaginaweb/moda/v1.html",
                "activo": False
            }
        }
    },
    "profesionales": {
        "orden": 4,
        "nombre": {
            "es": "Profesionales y Bienes Raíces",
            "en": "Professionals & Real Estate",
            "fr": "Professionnels & Immobilier"
        },
        "subtitulo": {
            "es": "Inmobiliarias, abogados, contadores y arquitectos",
            "en": "Real estate, lawyers, accountants & architects",
            "fr": "Immobilier, avocats, comptables et architectes"
        },
        "icono": "ph-buildings",
        "activo": False,
        "variantes": {
            "v1": {
                "nombre": {
                    "es": "Ejecutivo Sobrio",
                    "en": "Clean Executive",
                    "fr": "Exécutif Sobre"
                },
                "template": "creatupaginaweb/profesionales/v1.html",
                "activo": False
            }
        }
    },
    "turismo": {
        "orden": 5,
        "nombre": {
            "es": "Turismo y Experiencias",
            "en": "Tourism & Experiences",
            "fr": "Tourisme & Expériences"
        },
        "subtitulo": {
            "es": "Tours, traslados privados, yates y hospedaje",
            "en": "Tours, private transfers, yachts & stays",
            "fr": "Excursions, transferts privés, yachts et séjours"
        },
        "icono": "ph-compass",
        "activo": False,
        "variantes": {
            "v1": {
                "nombre": {
                    "es": "Caribe Directo",
                    "en": "Direct Caribbean",
                    "fr": "Caraïbes Direct"
                },
                "template": "creatupaginaweb/turismo/v1.html",
                "activo": False
            }
        }
    },
    "mascotas": {
        "orden": 6,
        "nombre": {
            "es": "Mascotas y Veterinarias",
            "en": "Pets & Veterinary Clinics",
            "fr": "Animaux & Cliniques Vétérinaires"
        },
        "subtitulo": {
            "es": "Estéticas caninas, clínicas y hoteles pet",
            "en": "Pet grooming, vet clinics & pet hotels",
            "fr": "Toilettage, cliniques vétérinaires et pensions"
        },
        "icono": "ph-paw-print",
        "activo": False,
        "variantes": {
            "v1": {
                "nombre": {
                    "es": "Cálido Amigable",
                    "en": "Warm & Friendly",
                    "fr": "Chaleureux & Convivial"
                },
                "template": "creatupaginaweb/mascotas/v1.html",
                "activo": False
            }
        }
    }
}


def resolver_texto_nicho(campo, lang="es"):
    """
    ¿Por qué?: Helper que extrae el idioma pedido desde un diccionario {es, en, fr} o devuelve texto plano.
    ¿Para qué?: Evitar errores si algún campo futuro se escribe como cadena simple y aplicar cascada FR -> EN -> ES.
    """
    if not isinstance(campo, dict):
        return str(campo or "")
    if lang == "fr":
        return campo.get("fr") or campo.get("en") or campo.get("es", "")
    if lang == "en":
        return campo.get("en") or campo.get("es", "")
    return campo.get("es", "")


def obtener_nichos_activos(lang="es"):
    """
    ¿Por qué?: Filtra únicamente nichos y variantes con activo=True y resuelve sus textos al idioma activo.
    ¿Para qué?: Entregar a index_generador.html una lista lista para renderizar sin lógica de idioma en el HTML.
    """
    nichos_filtrados = []

    for slug, datos in CATALOGO_PLANTILLAS.items():
        if not datos.get("activo"):
            continue

        # ¿Por qué?: Resolvemos el nombre de cada variante activa a texto plano en el idioma actual.
        # ¿Para qué?: Que mapa_variantes en app.py y generador_form.js reciban cadenas limpias.
        variantes_activas = {
            v_slug: {
                "nombre": resolver_texto_nicho(v_info["nombre"], lang),
                "template": v_info["template"],
                "activo": v_info["activo"]
            }
            for v_slug, v_info in datos.get("variantes", {}).items()
            if v_info.get("activo")
        }

        if variantes_activas:
            nichos_filtrados.append({
                "slug": slug,
                "orden": datos.get("orden", 99),
                "nombre": resolver_texto_nicho(datos["nombre"], lang),
                "subtitulo": resolver_texto_nicho(datos["subtitulo"], lang),
                "icono": datos.get("icono", "ph-layout"),
                "variantes": variantes_activas
            })

    nichos_filtrados.sort(key=lambda item: item["orden"])
    return nichos_filtrados