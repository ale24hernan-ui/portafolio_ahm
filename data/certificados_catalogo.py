# ==============================================================================
# ARCHIVO: data/certificados_catalogo.py
# ¿Por qué?: Centralizamos tus certificaciones oficiales en un catálogo por rama en memoria RAM.
# ¿Para qué?: Mostrar credenciales con formato oficial al pie de /tecnologia, /logistica y /softskills
#             sin sobrecargar PostgreSQL (Neon) y traduciéndose automáticamente a ES / EN / FR.
# ==============================================================================

CERTIFICADOS_POR_RAMA = {
    # ==========================================================================
    # RAMA 1: TECNOLOGÍA, REDES, IA & CLOUD
    # ==========================================================================
    "tecnologia": [
        {
            "emisor": "Cisco Networking Academy • UVM",
            "fecha": {"es": "2026", "en": "2026", "fr": "2026"},
            "tipo": {"es": "Certificación Técnica", "en": "Technical Certification", "fr": "Certification Technique"},
            "titulo": {
                "es": "CCNA: Introduction to Networks",
                "en": "CCNA: Introduction to Networks",
                "fr": "CCNA : Introduction aux Réseaux"
            }
        },
        {
            "emisor": "Salesforce Trailhead",
            "fecha": {"es": "Mayo 2026", "en": "May 2026", "fr": "Mai 2026"},
            "tipo": {"es": "Insignia Oficial", "en": "Official Credential", "fr": "Badge Officiel"},
            "titulo": {
                "es": "Agentblazer Champion (Agentforce & IA)",
                "en": "Agentblazer Champion (Agentforce & AI)",
                "fr": "Agentblazer Champion (Agentforce & IA)"
            }
        },
        {
            "emisor": "Santander Open Academy",
            "fecha": {"es": "Abril 2026", "en": "April 2026", "fr": "Avril 2026"},
            "tipo": {"es": "Certificado de Curso", "en": "Course Certificate", "fr": "Certificat de Cours"},
            "titulo": {
                "es": "Introducción a la Ingeniería en Inteligencia Artificial",
                "en": "Introduction to Artificial Intelligence Engineering",
                "fr": "Introduction à l'Ingénierie de l'Intelligence Artificielle"
            }
        },
        {
            "emisor": "Ibero • Salesforce",
            "fecha": {"es": "Abril 2026", "en": "April 2026", "fr": "Avril 2026"},
            "tipo": {"es": "Certificado Especializado", "en": "Specialized Certificate", "fr": "Certificat Spécialisé"},
            "titulo": {
                "es": "Inteligencia Artificial Aplicada (Ecosistema Salesforce)",
                "en": "Applied Artificial Intelligence (Salesforce Ecosystem)",
                "fr": "Intelligence Artificielle Appliquée (Écosystème Salesforce)"
            }
        },
        {
            "emisor": "Universidad del Valle de México (UVM)",
            "fecha": {"es": "Marzo 2026", "en": "March 2026", "fr": "Mars 2026"},
            "tipo": {"es": "Diploma Digital", "en": "Digital Diploma", "fr": "Diplôme Numérique"},
            "titulo": {
                "es": "Inteligencia Artificial: Principios y Aplicaciones",
                "en": "Artificial Intelligence: Principles & Applications",
                "fr": "Intelligence Artificielle : Principes et Applications"
            }
        },
        {
            "emisor": "Universidad del Valle de México (UVM)",
            "fecha": {"es": "2026", "en": "2026", "fr": "2026"},
            "tipo": {"es": "Certificado Profesional", "en": "Professional Certificate", "fr": "Certificat Professionnel"},
            "titulo": {
                "es": "Inteligencia Artificial como Herramienta de Trabajo",
                "en": "Artificial Intelligence as a Workplace Tool",
                "fr": "L'Intelligence Artificielle comme Outil de Travail"
            }
        }
    ],

    # ==========================================================================
    # RAMA 2: LOGÍSTICA, CADENA DE SUMINISTRO & SEGURIDAD INDUSTRIAL
    # ==========================================================================
    "logistica": [
        {
            "emisor": "Universidad del Valle de México (UVM)",
            "fecha": {"es": "Julio 2026", "en": "July 2026", "fr": "Juillet 2026"},
            "tipo": {"es": "Diploma Especializado", "en": "Specialized Diploma", "fr": "Diplôme Spécialisé"},
            "titulo": {
                "es": "Factibilidad, Diseño y KPIs de la Cadena de Suministro",
                "en": "Supply Chain Feasibility, Design & KPIs",
                "fr": "Faisabilité, Conception et KPIs de la Chaîne Logistique"
            }
        },
        {
            "emisor": "Seguridad Industrial del Sureste • STPS",
            "fecha": {"es": "Marzo 2026", "en": "March 2026", "fr": "Mars 2026"},
            "tipo": {"es": "Constancia Oficial DC-3", "en": "Official DC-3 Credential", "fr": "Attestation Officielle DC-3"},
            "titulo": {
                "es": "Seguridad en Operaciones y Maniobras con Montacargas",
                "en": "Safe Forklift Operations & Material Handling",
                "fr": "Sécurité des Opérations et Manœuvres de Chariots Élévateurs"
            }
        },
        {
            "emisor": "Universidad del Valle de México (UVM)",
            "fecha": {"es": "Diciembre 2025", "en": "December 2025", "fr": "Décembre 2025"},
            "tipo": {"es": "Certificado Especializado", "en": "Specialized Certificate", "fr": "Certificat Spécialisé"},
            "titulo": {
                "es": "Pronósticos, Análisis y Planeación de la Demanda, Inventarios y Almacenes",
                "en": "Demand Forecasting, Inventory Analysis & Warehouse Planning",
                "fr": "Prévisions, Analyse de la Demande, Stocks et Entrepôts"
            }
        }
    ],

    # ==========================================================================
    # RAMA 3: SOFT SKILLS, LIDERAZGO & IDIOMAS
    # ==========================================================================
    "softskills": [
        {
            "emisor": "Universidad del Valle de México (UVM)",
            "fecha": {"es": "Noviembre 2026", "en": "November 2026", "fr": "Novembre 2026"},
            "tipo": {"es": "Certificado de Competencias", "en": "Competency Certificate", "fr": "Certificat de Compétences"},
            "titulo": {
                "es": "Empatía para Resolver",
                "en": "Empathy to Solve Problems",
                "fr": "Empathie pour Résoudre"
            }
        },
        {
            "emisor": "Universidad del Valle de México (UVM)",
            "fecha": {"es": "Noviembre 2026", "en": "November 2026", "fr": "Novembre 2026"},
            "tipo": {"es": "Certificado de Competencias", "en": "Competency Certificate", "fr": "Certificat de Compétences"},
            "titulo": {
                "es": "Transformar para Impactar",
                "en": "Transform to Create Impact",
                "fr": "Transformer pour Impacter"
            }
        },
        {
            "emisor": "Universidad del Valle de México (UVM)",
            "fecha": {"es": "Noviembre 2026", "en": "November 2026", "fr": "Novembre 2026"},
            "tipo": {"es": "Certificado de Competencias", "en": "Competency Certificate", "fr": "Certificat de Compétences"},
            "titulo": {
                "es": "Solucionar para Cambiar",
                "en": "Solving to Drive Change",
                "fr": "Résoudre pour Changer"
            }
        },
        {
            "emisor": "Universidad Veracruzana (UV)",
            "fecha": {"es": "2026", "en": "2026", "fr": "2026"},
            "tipo": {"es": "Constancia Oficial", "en": "Official Record", "fr": "Attestation Officielle"},
            "titulo": {
                "es": "Autorregulación y Gestión Emocional",
                "en": "Self-Regulation & Emotional Management",
                "fr": "Autorégulation et Gestion Émotionnelle"
            }
        },
        {
            "emisor": "Universidad Veracruzana (UV)",
            "fecha": {"es": "Mayo 2021", "en": "May 2021", "fr": "Mai 2021"},
            "tipo": {"es": "Certificación de Idioma", "en": "Language Certification", "fr": "Certification Linguistique"},
            "titulo": {
                "es": "Certificación de Idioma Inglés — Nivel C",
                "en": "English Language Certification — Level C",
                "fr": "Certification de Langue Anglaise — Niveau C"
            }
        }
    ]
}


def obtener_certificados(rama, lang="es"):
    """
    ¿Por qué?: Función limpia que devuelve la lista de certificados de una rama ya resuelta en el idioma activo.
    ¿Para qué?: Que la plantilla _certificados.html sea súper simple y no contenga lógica de respaldo.
    """
    lista_cruda = CERTIFICADOS_POR_RAMA.get(rama, [])
    resultado = []
    for cert in lista_cruda:
        resultado.append({
            "emisor": cert["emisor"],
            "titulo": cert["titulo"].get(lang, cert["titulo"]["es"]),
            "fecha": cert["fecha"].get(lang, cert["fecha"]["es"]),
            "tipo": cert["tipo"].get(lang, cert["tipo"]["es"])
        })
    return resultado