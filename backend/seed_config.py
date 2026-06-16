"""
Initial catalog seed data.

For a new white-label store, replace the categories and products below before
the first production startup. The seed only runs when the categories collection
is empty.
"""

SEED_CATEGORIES = [
    {"name": "Quadros Abstratos", "icon": "palette"},
    {"name": "Paisagens", "icon": "image"},
    {"name": "Arte Contemporânea", "icon": "sparkles"},
    {"name": "Peças Decorativas", "icon": "gem"},
    {"name": "Coleção Especial", "icon": "star"},
]

SAMPLE_IMAGE_1 = (
    "https://images.unsplash.com/photo-1549887534-1541e9326642"
    "?crop=entropy&cs=srgb&fm=jpg&ixlib=rb-4.1.0&q=85"
)
SAMPLE_IMAGE_2 = (
    "https://images.unsplash.com/photo-1513519245088-0e12902e5a38"
    "?crop=entropy&cs=srgb&fm=jpg&ixlib=rb-4.1.0&q=85"
)
SAMPLE_IMAGE_3 = (
    "https://images.unsplash.com/photo-1579783902614-a3fb3927b6a5"
    "?crop=entropy&cs=srgb&fm=jpg&ixlib=rb-4.1.0&q=85"
)

SEED_PRODUCTS = [
    {
        "name": "Quadro Abstrato Terracota",
        "description": "Composição autoral em tons terrosos para salas e halls de entrada.",
        "category_name": "Quadros Abstratos",
        "price": 489.90,
        "promo_active": True,
        "promo_price": 429.90,
        "image_url": SAMPLE_IMAGE_1,
    },
    {
        "name": "Quadro Linhas Douradas",
        "description": "Arte abstrata com detalhes em dourado e acabamento elegante.",
        "category_name": "Quadros Abstratos",
        "price": 560.00,
        "promo_active": False,
        "promo_price": None,
        "image_url": SAMPLE_IMAGE_2,
    },
    {
        "name": "Paisagem Serra ao Entardecer",
        "description": "Quadro decorativo inspirado na luz quente do fim de tarde.",
        "category_name": "Paisagens",
        "price": 620.00,
        "promo_active": False,
        "promo_price": None,
        "image_url": SAMPLE_IMAGE_3,
    },
    {
        "name": "Paisagem Mar Calmo",
        "description": "Obra em paleta suave para quartos, escritórios e áreas de descanso.",
        "category_name": "Paisagens",
        "price": 540.00,
        "promo_active": True,
        "promo_price": 489.00,
        "image_url": SAMPLE_IMAGE_2,
    },
    {
        "name": "Tela Contemporânea Movimento",
        "description": "Pintura com formas orgânicas e presença visual marcante.",
        "category_name": "Arte Contemporânea",
        "price": 780.00,
        "promo_active": False,
        "promo_price": None,
        "image_url": SAMPLE_IMAGE_1,
    },
    {
        "name": "Composição Minimalista Areia",
        "description": "Arte contemporânea em tons neutros para ambientes sofisticados.",
        "category_name": "Arte Contemporânea",
        "price": 690.00,
        "promo_active": True,
        "promo_price": 629.00,
        "image_url": SAMPLE_IMAGE_3,
    },
    {
        "name": "Vaso Escultural Off White",
        "description": "Peça decorativa artesanal para aparadores, estantes e mesas laterais.",
        "category_name": "Peças Decorativas",
        "price": 189.90,
        "promo_active": False,
        "promo_price": None,
        "image_url": SAMPLE_IMAGE_2,
    },
    {
        "name": "Escultura de Mesa Bronze",
        "description": "Objeto decorativo com acabamento metálico para compor ambientes.",
        "category_name": "Peças Decorativas",
        "price": 249.00,
        "promo_active": False,
        "promo_price": None,
        "image_url": SAMPLE_IMAGE_1,
    },
    {
        "name": "Coleção Especial Díptico Lena",
        "description": "Par de quadros autorais para criar uma parede de destaque.",
        "category_name": "Coleção Especial",
        "price": 1180.00,
        "promo_active": True,
        "promo_price": 1049.00,
        "image_url": SAMPLE_IMAGE_3,
    },
    {
        "name": "Coleção Especial Jardim Interno",
        "description": "Obra decorativa de edição limitada com paleta natural e elegante.",
        "category_name": "Coleção Especial",
        "price": 940.00,
        "promo_active": False,
        "promo_price": None,
        "image_url": SAMPLE_IMAGE_2,
    },
    {
        "name": "Quadro Texturas do Ateliê",
        "description": "Tela com camadas de textura e acabamento manual.",
        "category_name": "Quadros Abstratos",
        "price": 720.00,
        "promo_active": True,
        "promo_price": 659.00,
        "image_url": SAMPLE_IMAGE_3,
    },
]
