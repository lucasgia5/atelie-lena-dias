"""White-label brand configuration.

For a new store, this is the main file to edit for brand identity:
name, logo, colors, banner, WhatsApp, Pix, address and public domain.

Current store:
- name: "Ateliê Lena Dias"
- tagline: "Arte autoral para transformar ambientes"
- primary_color / secondary_color: warm gallery palette
- banner_url: hero image showing wall art and decorated interiors
"""

STORE_CONFIG = {
    "name": "Ateliê Lena Dias",
    "tagline": "Arte autoral para transformar ambientes",
    "search_placeholder": "Buscar quadros e peças decorativas...",
    "logo_url": "",  # leave empty to render text logo
    "primary_color": "#2F2A26",
    "secondary_color": "#C8A86A",
    "whatsapp_number": "5511984122002",  # international format, digits only
    "address": "Ateliê Lena Dias - São Paulo - SP",
    "pix_key": "lucasrgiaquinto@gmail.com",
    "pix_key_type": "lucasrgiaquinto@gmail.com",
    "banner_url": "https://images.unsplash.com/photo-1513519245088-0e12902e5a38?crop=entropy&cs=srgb&fm=jpg&ixlib=rb-4.1.0&q=85",
    "public_domain": "",
    "currency_symbol": "R$",
    "currency_code": "BRL",
    "delivery_note": "Entrega combinada para quadros e peças decorativas.",
    "checkout_note": "Seu pedido será aberto no WhatsApp do ateliê já preenchido.",
}
