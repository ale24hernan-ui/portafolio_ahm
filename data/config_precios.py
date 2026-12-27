# ==============================================================================
# ARCHIVO: data/config_precios.py
# ¿Por qué?: Centralizamos el tarifario oficial MXN / CAD / USD y sus notas fiscales en un solo módulo.
# ¿Para qué?: Ajustar cualquier precio o divisa en segundos sin tocar HTML, JavaScript ni app.py.
# ==============================================================================

# ¿Por qué?: Tupla inmutable con la lista blanca de divisas soportadas.
# ¿Para qué?: Validar cualquier parámetro ?currency= o ruta /moneda/<codigo> de forma segura.
MONEDAS_VALIDAS = ("MXN", "CAD", "USD")


def moneda_sugerida_por_idioma(lang):
    """
    ¿Por qué?: Mapea el idioma activo a la divisa comercial más probable para el primer contacto.
    ¿Para qué?: Sugerir MXN en español, CAD en francés (Quebec/Canadá) y USD en inglés,
    siempre permitiendo al usuario cambiar de moneda con 1 clic de forma independiente.
    """
    mapa = {
        "es": "MXN",
        "fr": "CAD",
        "en": "USD"
    }
    return mapa.get(lang, "MXN")


# ¿Por qué?: Estructura de tarifas comerciales limpias (sin centavos) alineada a tu Análisis de Arquitectura v2.
# ¿Para qué?: Mantener consistencia total entre la portada (/creatupaginaweb) y el modal de cotización (_barra_cotizar.html).
TARIFARIO_MONEDAS = {
    "MXN": {
        "codigo": "MXN",
        "es_mexico": True,
        "dominio_rango": "$300–$600 MXN",
        "fiscal_corta": {
            "es": "+ 16% IVA únicamente en caso de requerir factura CFDI",
            "en": "+ 16% VAT (IVA) only if a Mexican CFDI invoice is required",
            "fr": "+ 16 % TVA (IVA) uniquement si une facture CFDI mexicaine est requise"
        },
        "fiscal_larga": {
            "es": "Todos los precios están en pesos mexicanos (MXN) y son más 16% de IVA únicamente en caso de requerir factura CFDI.",
            "en": "All prices are in Mexican Pesos (MXN) and subject to +16% VAT only when a Mexican CFDI tax invoice is requested.",
            "fr": "Tous les prix sont en pesos mexicains (MXN) et soumis à +16 % de TVA uniquement si une facture fiscale CFDI est demandée."
        },
        "paquetes": {
            "esencial_6500": {
                "precio": "$6,500 MXN",
                "anticipo": "$3,250",
                "entrega_pago": "$3,250",
                "mant_mes": "$650",
                "mant_anual": "$6,500",
                "mant_ahorro": "$1,300"
            },
            "completo_12500": {
                "precio": "$12,500 MXN",
                "anticipo": "$6,250",
                "entrega_pago": "$6,250",
                "mant_mes": "$950",
                "mant_anual": "$9,500",
                "mant_ahorro": "$1,900"
            },
            "medida_24000": {
                "precio": "$24,000 MXN",
                "anticipo": "$12,000+",
                "entrega_pago": "$12,000+",
                "mant_mes": "$1,800",
                "mant_anual": "$18,000",
                "mant_ahorro": "$3,600"
            }
        }
    },
    "CAD": {
        "codigo": "CAD",
        "es_mexico": False,
        "dominio_rango": "$15–$25 CAD",
        "fiscal_corta": {
            "es": "Impuestos excluidos • Factura Internacional",
            "en": "Taxes excl. • International Invoice",
            "fr": "Taxes en sus • Facture Internationale"
        },
        "fiscal_larga": {
            "es": "Precios expresados en dólares canadienses (CAD). Se emite factura internacional de servicios digitales (impuestos locales no incluidos).",
            "en": "Prices listed in Canadian Dollars (CAD). International digital services invoice provided (local taxes excluded).",
            "fr": "Prix indiqués en dollars canadiens (CAD). Facture internationale de services numériques fournie (taxes locales en sus)."
        },
        "paquetes": {
            "esencial_6500": {
                "precio": "$550 CAD",
                "anticipo": "$275",
                "entrega_pago": "$275",
                "mant_mes": "$55",
                "mant_anual": "$550",
                "mant_ahorro": "$110"
            },
            "completo_12500": {
                "precio": "$1,050 CAD",
                "anticipo": "$525",
                "entrega_pago": "$525",
                "mant_mes": "$80",
                "mant_anual": "$800",
                "mant_ahorro": "$160"
            },
            "medida_24000": {
                "precio": "$2,000 CAD",
                "anticipo": "$1,000+",
                "entrega_pago": "$1,000+",
                "mant_mes": "$150",
                "mant_anual": "$1,500",
                "mant_ahorro": "$300"
            }
        }
    },
    "USD": {
        "codigo": "USD",
        "es_mexico": False,
        "dominio_rango": "$12–$20 USD",
        "fiscal_corta": {
            "es": "Impuestos excluidos • Factura Internacional",
            "en": "Taxes excl. • International Invoice",
            "fr": "Taxes en sus • Facture Internationale"
        },
        "fiscal_larga": {
            "es": "Precios expresados en dólares estadounidenses (USD). Se emite factura internacional de servicios digitales (impuestos locales no incluidos).",
            "en": "Prices listed in US Dollars (USD). International digital services invoice provided (local taxes excluded).",
            "fr": "Prix indiqués en dollars américains (USD). Facture internationale de services numériques fournie (taxes locales en sus)."
        },
        "paquetes": {
            "esencial_6500": {
                "precio": "$390 USD",
                "anticipo": "$195",
                "entrega_pago": "$195",
                "mant_mes": "$39",
                "mant_anual": "$390",
                "mant_ahorro": "$78"
            },
            "completo_12500": {
                "precio": "$750 USD",
                "anticipo": "$375",
                "entrega_pago": "$375",
                "mant_mes": "$59",
                "mant_anual": "$590",
                "mant_ahorro": "$118"
            },
            "medida_24000": {
                "precio": "$1,450 USD",
                "anticipo": "$725+",
                "entrega_pago": "$725+",
                "mant_mes": "$110",
                "mant_anual": "$1,100",
                "mant_ahorro": "$220"
            }
        }
    }
}


def obtener_tarifario(moneda="MXN", lang="es"):
    """
    ¿Por qué?: Resuelve el diccionario de precios de la moneda activa junto con sus notas fiscales en el idioma activo.
    ¿Para qué?: Entregar a Jinja2 un objeto 'precios' listo para pintar en pantalla sin lógica condicional compleja.
    """
    codigo = moneda.upper() if isinstance(moneda, str) and moneda.upper() in MONEDAS_VALIDAS else "MXN"
    base = TARIFARIO_MONEDAS[codigo]

    # ¿Por qué?: Aplicamos la misma cascada de respaldo (FR -> EN -> ES) usada en services/i18n.py.
    # ¿Para qué?: Garantizar que jamás exista una nota fiscal vacía.
    def _txt(campo):
        if lang == "fr":
            return campo.get("fr") or campo.get("en") or campo["es"]
        if lang == "en":
            return campo.get("en") or campo["es"]
        return campo["es"]

    return {
        "codigo": base["codigo"],
        "es_mexico": base["es_mexico"],
        "dominio_rango": base["dominio_rango"],
        "fiscal_corta": _txt(base["fiscal_corta"]),
        "fiscal_larga": _txt(base["fiscal_larga"]),
        "paquetes": base["paquetes"]
    }