# ==============================================================================
# ARCHIVO: data/proyectos_catalogo.py
# ¿Por qué?: Centralizamos todos tus proyectos de software y sprints de Data Science en un solo registro.
# ¿Para qué?: Escalar mañana a Sprint 15, 16 o nuevos clientes agregando solo un diccionario,
#             sin duplicar tarjetas HTML ni crear rutas nuevas en app.py.
# ==============================================================================

PROYECTOS_CATALOGO = {
    # ==========================================================================
    # CATEGORÍA 1: SISTEMAS EN PRODUCCIÓN (ORDENADOS POR PRIORIDAD)
    # ==========================================================================
    "sistemas": [
        {
            "slug": "apex",
            "prioridad": 1,
            "activo": True,
            "badge_icono": "ph-chart-line-up",
            "badge": {
                "es": "Caso Auditado en Producción",
                "en": "Audited Production Case",
                "fr": "Cas Audité en Production"
            },
            "titulo": {
                "es": "Proyecto Gran Blanco (Asistente Operativo Híbrido APEX)",
                "en": "Project Gran Blanco (APEX Hybrid Operational Assistant)",
                "fr": "Projet Gran Blanco (Assistant Opérationnel Hybride APEX)"
            },
            "fecha": {
                "es": "Iniciativa Personal de Automatización • Arquitectura ERP/CRM",
                "en": "Personal Automation Initiative • ERP/CRM Architecture",
                "fr": "Initiative Personnelle d'Automatisation • Architecture ERP/CRM"
            },
            "descripcion": {
                "es": "Proyecto personal nacido al observar la brecha digital en la operación mayorista B2B: diseñé a APEX sobre infraestructura propia ($0 CAPEX) para reducir al mínimo los pasos entre el punto A y el punto B mediante WhatsApp y correo, logrando +115.7% de ROI neto auditado y 87.2% de reducción real de tiempo.",
                "en": "Personal initiative born from bridging the digital gap in wholesale B2B operations: I architected APEX on self-hosted infrastructure ($0 CAPEX) to minimize steps from point A to point B via WhatsApp and email, achieving +115.7% audited net ROI and 87.2% real time reduction.",
                "fr": "Initiative personnelle née pour réduire la fracture numérique dans les opérations de gros B2B : j'ai conçu APEX sur infrastructure auto-hébergée (0 $ CAPEX) pour minimiser les étapes entre A et B via WhatsApp et courriel, atteignant +115,7 % de ROI net audité et 87,2 % de réduction réelle du temps."
            },
            "impacto": {
                "es": [
                    "Puente Accesible por WhatsApp: Orquestación autohospedada en Docker y n8n conectada a WhatsApp Business Cloud API oficial con entrada por notas de voz y listas.",
                    "Inteligencia Invisible y Auditada: Clasificador de IA en JSON puro, generación de documentos con Gotenberg y telemetría real en PostgreSQL (+41 horas liberadas al equipo)."
                ],
                "en": [
                    "Accessible WhatsApp Bridge: Self-hosted Docker and n8n orchestration connected to the official WhatsApp Business Cloud API supporting voice notes and free-text lists.",
                    "Invisible Audited Intelligence: Pure-JSON AI intent classifier, open-source document generation with Gotenberg, and live PostgreSQL telemetry (+41 team hours freed)."
                ],
                "fr": [
                    "Passerelle WhatsApp Accessible : Orchestration auto-hébergée sous Docker et n8n connectée à l'API officielle WhatsApp Business Cloud avec notes vocales et listes.",
                    "Intelligence Invisible et Auditée : Classificateur IA en JSON pur, génération de documents avec Gotenberg et télémétrie réelle sous PostgreSQL (+41 heures libérées)."
                ]
            },
            "tags": ["Python", "n8n", "Docker", "PostgreSQL", "WhatsApp Cloud API", "Gotenberg"],
            "accion": {
                "tipo": "ruta_flask",
                "destino": "apex_resultados",
                "estilo": "primary",
                "icono": "ph-presentation-chart",
                "texto": {
                    "es": "Ver Resultados y ROI de APEX",
                    "en": "View APEX Results & ROI",
                    "fr": "Voir les Résultats et le ROI d'APEX"
                }
            }
        },
        {
            "slug": "creatupaginaweb",
            "prioridad": 2,
            "activo": True,
            "badge_icono": "ph-sparkle",
            "badge": {
                "es": "Demo Interactiva en Vivo",
                "en": "Live Interactive Demo",
                "fr": "Démo Interactive en Direct"
            },
            "titulo": {
                "es": "SoyMonroy Web — Generador de Sitios en 30 Segundos",
                "en": "SoyMonroy Web — 30-Second Website Preview Generator",
                "fr": "SoyMonroy Web — Générateur de Sites en 30 Secondes"
            },
            "fecha": {
                "es": "2026 | Producto Digital Propio (/creatupaginaweb)",
                "en": "2026 | Proprietary Digital Product (/creatupaginaweb)",
                "fr": "2026 | Produit Numérique Propre (/creatupaginaweb)"
            },
            "descripcion": {
                "es": "Motor escalable que permite a dueños de negocios visualizar al instante una muestra real y personalizada de su propia página web ingresando únicamente 4 datos, sin fricción técnica y con enfoque Mobile-First.",
                "en": "Scalable engine that lets business owners instantly preview a real, customized version of their website using just 4 inputs—zero technical friction and Mobile-First design.",
                "fr": "Moteur évolutif permettant aux propriétaires d'entreprise de visualiser instantanément un aperçu personnalisé de leur site web en 4 champs, sans friction technique et Mobile-First."
            },
            "impacto": {
                "es": [
                    "Arquitectura Basada en Catálogo: Rutas dinámicas en Flask listas para escalar nichos y pruebas A/B sin duplicar código.",
                    "Ingeniería de Datos y Seguridad: Persistencia en PostgreSQL (Neon) con protección anti-bots (honeypot), blindaje contra SQL Injection y analítica GA4 + Clarity."
                ],
                "en": [
                    "Catalog-Driven Architecture: Dynamic Flask routing ready to scale industry niches and A/B design variants without code duplication.",
                    "Data Engineering & Security: PostgreSQL (Neon) persistence with honeypot anti-bot defense, parameterized SQL Injection protection, and GA4 + Clarity analytics."
                ],
                "fr": [
                    "Architecture Pilotée par Catalogue : Routes dynamiques Flask prêtes à déployer de nouveaux créneaux et tests A/B sans dupliquer le code.",
                    "Ingénierie des Données & Sécurité : Persistance PostgreSQL (Neon) avec protection anti-bots (honeypot), défense contre l'injection SQL et analytique GA4 + Clarity."
                ]
            },
            "tags": ["Python", "Flask", "PostgreSQL (Neon)", "Vanilla JS", "GA4 & Clarity"],
            "accion": {
                "tipo": "ruta_flask",
                "destino": "creatupaginaweb_index",
                "estilo": "primary",
                "icono": "ph-magic-wand",
                "texto": {
                    "es": "Probar Generador en Vivo",
                    "en": "Try Live Generator",
                    "fr": "Essayer le Générateur en Direct"
                }
            }
        },
        {
            "slug": "art-tours-transfer",
            "prioridad": 3,
            "activo": True,
            "badge_icono": "ph-globe",
            "badge": {
                "es": "En Producción",
                "en": "Live in Production",
                "fr": "En Production"
            },
            "titulo": {
                "es": "Art-Tours Transfer (SaaS Logístico B2B)",
                "en": "Art-Tours Transfer (B2B Logistics SaaS)",
                "fr": "Art-Tours Transfer (SaaS Logistique B2B)"
            },
            "fecha": {
                "es": "2026 | Plataforma de Gestión y Transporte Turístico",
                "en": "2026 | Fleet & Private Transfer Management Platform",
                "fr": "2026 | Plateforme de Gestion et Transport Touristique"
            },
            "descripcion": {
                "es": "Plataforma web y sistema SaaS de reservas y logística de transporte turístico e interurbano en Cancún y la Riviera Maya, creado para simplificar el control de unidades en ruta y automatizar confirmaciones sin papeleo manual.",
                "en": "Web platform and SaaS booking system for private tourist and intercity transportation in Cancun and the Riviera Maya, built to streamline fleet dispatch and automate confirmations without manual paperwork.",
                "fr": "Plateforme web et système SaaS de réservation et logistique de transport touristique à Cancún et sur la Riviera Maya, conçu pour simplifier le suivi de flotte et automatiser les confirmations sans paperasse."
            },
            "impacto": {
                "es": [
                    "Arquitectura backend construida con Python y Flask servida mediante Gunicorn en Render.",
                    "Generación instantánea de comprobantes y disparo de eventos hacia flujos automatizados.",
                    "Base de datos relacional migrada a PostgreSQL (Neon) e interfaz ágil en Vanilla JavaScript."
                ],
                "en": [
                    "Backend architecture built with Python and Flask, served via Gunicorn on Render.",
                    "Instant voucher generation and webhook event triggers into automated workflows.",
                    "Relational database migrated to PostgreSQL (Neon) with a lightweight Vanilla JavaScript UI."
                ],
                "fr": [
                    "Architecture backend développée en Python et Flask, servie par Gunicorn sur Render.",
                    "Génération instantanée de reçus et déclenchement d'événements vers des flux automatisés.",
                    "Base de données relationnelle migrée sur PostgreSQL (Neon) et interface réactive en Vanilla JavaScript."
                ]
            },
            "tags": ["Python", "Flask", "PostgreSQL", "Gunicorn", "Render", "Vanilla JS"],
            "accion": {
                "tipo": "externo",
                "destino": "https://art-tours-transfer.onrender.com",
                "estilo": "outline",
                "icono": "ph-arrow-square-out",
                "texto": {
                    "es": "Visitar Art-Tours Transfer",
                    "en": "Visit Art-Tours Transfer",
                    "fr": "Visiter Art-Tours Transfer"
                }
            }
        },
        {
            "slug": "brave-power-studio",
            "prioridad": 4,
            "activo": True,
            "badge_icono": "ph-globe",
            "badge": {
                "es": "Cliente Privado",
                "en": "Client Deployment",
                "fr": "Déploiement Client"
            },
            "titulo": {
                "es": "Brave Power Studio & Soluciones Digitales",
                "en": "Brave Power Studio & Digital Solutions",
                "fr": "Brave Power Studio & Solutions Numériques"
            },
            "fecha": {
                "es": "2026 | Estudio de Indoor Cycling & Wellness (Xalapa)",
                "en": "2026 | Indoor Cycling & Sound Healing Studio",
                "fr": "2026 | Studio de Cycling Indoor & Bien-être"
            },
            "descripcion": {
                "es": "Desarrollo de plataforma web y experiencia de reservas para estudio de entrenamiento y sound healing en Xalapa, Veracruz, ahorrando horas de gestión manual a su fundadora y mejorando la conversión desde dispositivos móviles.",
                "en": "Web platform and booking experience for an indoor cycling and sound healing studio, saving hours of manual coordination for its founder while boosting mobile conversions.",
                "fr": "Développement d'une plateforme web et d'un parcours de réservation pour un studio de cycling indoor et bain sonore, réduisant la gestion manuelle et optimisant la conversion mobile."
            },
            "impacto": {
                "es": [
                    "Flujos de agendamiento intuitivos integrados con avisos y seguimiento por WhatsApp.",
                    "Diseño responsivo enfocado en velocidad de carga para reservar en segundos desde el teléfono."
                ],
                "en": [
                    "Intuitive class scheduling flows integrated with automated WhatsApp notifications.",
                    "Mobile-first responsive design built for fast booking in seconds from any smartphone."
                ],
                "fr": [
                    "Parcours de réservation intuitifs intégrés aux notifications automatisées par WhatsApp.",
                    "Design adaptatif axé sur la rapidité pour réserver en quelques secondes depuis un téléphone."
                ]
            },
            "tags": ["HTML5", "CSS3", "JavaScript", "Flask", "WhatsApp Workflows"],
            "accion": {
                "tipo": "externo",
                "destino": "https://bravepowerstudio.onrender.com/",
                "estilo": "outline",
                "icono": "ph-arrow-square-out",
                "texto": {
                    "es": "Visitar Brave Power Studio",
                    "en": "Visit Brave Power Studio",
                    "fr": "Visiter Brave Power Studio"
                }
            }
        }
    ],

    # ==========================================================================
    # CATEGORÍA 2: CIENCIA DE DATOS & MACHINE LEARNING (CONECTADOS A /demos)
    # ==========================================================================
    "ml": [
        {
            "slug": "sprint14",
            "prioridad": 1,
            "activo": True,
            "badge_icono": "ph-flask",
            "badge": {
                "es": "Demo Interactiva en /demos",
                "en": "Interactive Lab in /demos",
                "fr": "Labo Interactif dans /demos"
            },
            "titulo": {
                "es": "Álgebra Lineal, Privacidad ML & Escalado k-NN",
                "en": "Linear Algebra, ML Privacy & k-NN Scaling",
                "fr": "Algèbre Linéaire, Confidentialité ML & Mise à l'Échelle k-NN"
            },
            "fecha": {
                "es": "Diciembre 2026 | TripleTen Sprint 14",
                "en": "December 2026 | TripleTen Sprint 14",
                "fr": "Décembre 2026 | TripleTen Sprint 14"
            },
            "descripcion": {
                "es": "Algoritmo de ofuscación matricial (X' = X·P) para proteger datos personales sin perder 0.00% de precisión predictiva en Regresión Lineal propia, junto con demostración interactiva del impacto de MaxAbsScaler en k-NN (F1 de 0.00 a 0.9583).",
                "en": "Matrix obfuscation algorithm (X' = X·P) protecting sensitive customer data with 0.00% predictive loss in a custom Linear Regression model, paired with live proof of MaxAbsScaler impact on k-NN (F1 from 0.00 to 0.9583).",
                "fr": "Algorithme d'obfuscation matricielle (X' = X·P) protégeant les données sensibles avec 0,00 % de perte prédictive en régression linéaire maison, accompagné d'une preuve en direct de l'impact de MaxAbsScaler sur k-NN (F1 de 0,00 à 0,9583)."
            },
            "impacto": {
                "es": [
                    "Demostración analítica y numérica de invariancia predictiva con matrices invertibles en NumPy.",
                    "Simulador en vivo en el navegador para editar perfiles, rotar la matriz llave P y variar k vecinos."
                ],
                "en": [
                    "Analytical and numerical proof of predictive invariance using invertible matrices in NumPy.",
                    "In-browser live simulator to edit client profiles, regenerate key matrix P, and tune k neighbors."
                ],
                "fr": [
                    "Démonstration analytique et numérique de l'invariance prédictive par matrices inversibles en NumPy.",
                    "Simulateur en direct dans le navigateur pour modifier un profil, régénérer la matrice clé P et ajuster k."
                ]
            },
            "tags": ["NumPy", "Linear Algebra", "k-NN", "MaxAbsScaler", "Privacy ML"],
            "accion": {
                "tipo": "demo_ml",
                "destino": "sprint14",
                "estilo": "primary",
                "icono": "ph-play-circle",
                "texto": {
                    "es": "Probar Demo Sprint 14 en Vivo",
                    "en": "Launch Live Sprint 14 Demo",
                    "fr": "Lancer la Démo Sprint 14"
                }
            }
        },
        {
            "slug": "sprint12",
            "prioridad": 2,
            "activo": True,
            "badge_icono": None,
            "badge": None,
            "titulo": {
                "es": "Evaluación de Ganancias y Riesgo Petrolero",
                "en": "Oil Well Profit & Risk Assessment",
                "fr": "Évaluation des Profits et Risques Pétroliers"
            },
            "fecha": {
                "es": "Noviembre 2026 | TripleTen Sprint 12",
                "en": "November 2026 | TripleTen Sprint 12",
                "fr": "Novembre 2026 | TripleTen Sprint 12"
            },
            "descripcion": {
                "es": "Modelado predictivo para seleccionar la región óptima de perforación de 200 nuevos pozos petroleros maximizando el rendimiento financiero y acotando la probabilidad de pérdidas.",
                "en": "Predictive modeling to select the optimal drilling region for 200 new oil wells, maximizing financial return while bounding loss probability.",
                "fr": "Modélisation prédictive pour sélectionner la région optimale de forage de 200 nouveaux puits, maximisant le rendement financier tout en limitant le risque de perte."
            },
            "impacto": {
                "es": [
                    "Entrenamiento de modelos de Regresión Lineal para estimar reservas de crudo por región.",
                    "Aplicación de técnica de Bootstrapping (1,000 muestras) e intervalos de confianza del 95%."
                ],
                "en": [
                    "Trained Linear Regression models to estimate crude reserves across candidate regions.",
                    "Applied Bootstrapping (1,000 samples) with 95% confidence intervals for risk validation."
                ],
                "fr": [
                    "Entraînement de modèles de Régression Linéaire pour estimer les réserves par région.",
                    "Application du Bootstrapping (1 000 échantillons) et intervalles de confiance à 95 %."
                ]
            },
            "tags": ["Scikit-learn", "Bootstrapping", "Pandas", "NumPy"],
            "accion": None
        },
        {
            "slug": "sprint11",
            "prioridad": 3,
            "activo": True,
            "badge_icono": None,
            "badge": None,
            "titulo": {
                "es": "Predicción de Abandono de Clientes (Beta Bank)",
                "en": "Customer Churn Prediction (Beta Bank)",
                "fr": "Prédiction de l'Attrition Client (Beta Bank)"
            },
            "fecha": {
                "es": "Noviembre 2026 | TripleTen Sprint 11",
                "en": "November 2026 | TripleTen Sprint 11",
                "fr": "Novembre 2026 | TripleTen Sprint 11"
            },
            "descripcion": {
                "es": "Sistema de clasificación supervisada para anticipar la fuga de clientes bancarios (Churn) corrigiendo el fuerte desequilibrio de clases del conjunto de datos original.",
                "en": "Supervised classification system anticipating bank customer churn while resolving severe class imbalance in the original dataset.",
                "fr": "Système de classification supervisée anticipant le départ des clients bancaires (Churn) tout en corrigeant le fort déséquilibre des classes."
            },
            "impacto": {
                "es": [
                    "Comparativa de Árboles de Decisión, Bosques Aleatorios y Regresión Logística.",
                    "Optimización de métricas F1-Score y área bajo la curva (AUC-ROC) mediante sobremuestreo (Upsampling)."
                ],
                "en": [
                    "Benchmarked Decision Trees, Random Forests, and Logistic Regression architectures.",
                    "Optimized F1-Score and AUC-ROC metrics through targeted class upsampling."
                ],
                "fr": [
                    "Comparaison d'Arbres de Décision, Forêts Aléatoires et Régression Logistique.",
                    "Optimisation des métriques F1-Score et AUC-ROC par suréchantillonnage (Upsampling)."
                ]
            },
            "tags": ["Random Forest", "Upsampling", "AUC-ROC", "F1-Score"],
            "accion": None
        },
        {
            "slug": "sprints-base",
            "prioridad": 4,
            "activo": True,
            "badge_icono": None,
            "badge": None,
            "titulo": {
                "es": "Clasificación Megaline, SQL Zuber & App EDA",
                "en": "Megaline Classification, Zuber SQL & EDA Web App",
                "fr": "Classification Megaline, SQL Zuber & App EDA"
            },
            "fecha": {
                "es": "Septiembre - Noviembre 2026 | Sprints 7, 8 y 10",
                "en": "September - November 2026 | Sprints 7, 8 & 10",
                "fr": "Septembre - Novembre 2026 | Sprints 7, 8 et 10"
            },
            "descripcion": {
                "es": "Trilogía de proyectos fundacionales abarcando desde el despliegue de aplicaciones interactivas hasta pruebas de hipótesis estadísticas y clasificación multiclase.",
                "en": "Foundational trilogy covering interactive web app deployment, statistical hypothesis testing, and supervised classification.",
                "fr": "Trilogie fondatrice couvrant le déploiement d'applications interactives, les tests d'hypothèses statistiques et la classification supervisée."
            },
            "impacto": {
                "es": [
                    "Sprint 10 (Megaline): Recomendación de planes móviles Smart/Ultra con Machine Learning.",
                    "Sprint 8 (Zuber Chicago): Extracción web, consultas SQL relacionales y pruebas de hipótesis climáticas.",
                    "Sprint 7 (Vehicles AHM): Análisis exploratorio (EDA) desplegado como web app en Streamlit y Render."
                ],
                "en": [
                    "Sprint 10 (Megaline): Smart vs. Ultra mobile plan recommendation using Machine Learning.",
                    "Sprint 8 (Zuber Chicago): Web scraping, relational SQL queries, and weather hypothesis testing.",
                    "Sprint 7 (Vehicles AHM): Exploratory Data Analysis (EDA) deployed as a live Streamlit web app on Render."
                ],
                "fr": [
                    "Sprint 10 (Megaline) : Recommandation de forfaits mobiles Smart/Ultra par Machine Learning.",
                    "Sprint 8 (Zuber Chicago) : Extraction web, requêtes SQL relationnelles et tests d'hypothèses météo.",
                    "Sprint 7 (Vehicles AHM) : Analyse exploratoire (EDA) déployée en application Streamlit sur Render."
                ]
            },
            "tags": ["SQL", "SciPy", "Streamlit", "Git / GitHub"],
            "accion": None
        }
    ]
}


def _resolver_texto(campo, lang):
    """
    ¿Por qué?: Helper interno que extrae el idioma pedido con cascada de respaldo (FR -> EN -> ES).
    ¿Para qué?: Evitar errores si mañana agregas un proyecto rápido solo en español o inglés.
    """
    if campo is None:
        return None
    if lang == "fr":
        return campo.get("fr") or campo.get("en") or campo.get("es")
    if lang == "en":
        return campo.get("en") or campo.get("es")
    return campo.get("es")


def obtener_proyectos(categoria, lang="es"):
    """
    ¿Por qué?: Filtra proyectos activos por categoría, los ordena por 'prioridad' y resuelve su idioma.
    ¿Para qué?: Entregar a tecnologia.html una lista lista para iterar con un solo bucle Jinja2.
    """
    crudos = [
        p for p in PROYECTOS_CATALOGO.get(categoria, [])
        if p.get("activo", True)
    ]
    # ¿Por qué?: Ordenamos ascendentemente por el número entero de prioridad (1 aparece primero).
    # ¿Para qué?: Controlar qué proyecto destaca arriba editando un solo número en este catálogo.
    crudos.sort(key=lambda item: item.get("prioridad", 99))

    resultado = []
    for p in crudos:
        accion_resuelta = None
        if p.get("accion"):
            accion_resuelta = {
                "tipo": p["accion"]["tipo"],
                "destino": p["accion"]["destino"],
                "estilo": p["accion"]["estilo"],
                "icono": p["accion"]["icono"],
                "texto": _resolver_texto(p["accion"]["texto"], lang)
            }

        resultado.append({
            "slug": p["slug"],
            "badge_icono": p.get("badge_icono"),
            "badge": _resolver_texto(p.get("badge"), lang),
            "titulo": _resolver_texto(p["titulo"], lang),
            "fecha": _resolver_texto(p["fecha"], lang),
            "descripcion": _resolver_texto(p["descripcion"], lang),
            "impacto": _resolver_texto(p["impacto"], lang),
            "tags": p.get("tags", []),
            "accion": accion_resuelta
        })
    return resultado