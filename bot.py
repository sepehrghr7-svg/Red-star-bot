import json
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

TOKEN = 8387681765:AAHlr2BDcE9FBBq8c2PTtpcd6h9lkLBy23Q
CARD_NUMBER = "6219861963889646"

PRODUCTS = [
    {"id": "g200", "name": "200 Gem", "price": 43000},
    {"id": "g525", "name": "525 Gem", "price": 100000},
    {"id": "g1125", "name": "1125 Gem", "price": 200000},
    {"id": "g2350", "name": "2350 Gem", "price": 400000},
    {"id": "g6250", "name": "6250 Gem", "price": 980000},
    {"id": "g13500", "name": "13500 Gem", "price": 1920000},
    {"id": "c3000k", "name": "3,000,000 Coin", "price": 42000},
    {"id": "c9000k", "name": "9,000,000 Coin", "price": 145000},
    {"id": "c20m", "name": "20,000,000 Coin", "price": 265000},
    {"id": "c30m", "name": "30,000,000 Coin", "price": 345000},
    {"id": "c50m", "name": "50,000,000 Coin", "price": 515000},
    {"id": "c100m", "name": "100,000,000 Coin", "price": 1050000},
]

ORDERS_FILE = "orders.json"

def save_order(order: dict):
    try:
        if os.path.exists(ORDERS_FILE):
            with open(ORDERS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        else:
            data = []
    except Exception:
        data = []
    data.append(order)
    with open(ORDERS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to *RED STAR GEM BOT* 💎\n\nUse /catalog to view available products.",
        parse_mode="Markdown"
    )


async def catalog(update: Update, context: ContextTypes.DEFAULT_TYPE):
    buttons = [
        [InlineKeyboardButton(f"{p['name']} — {p['price']} Toman", callback_data=f"show_{p['id']}")]
        for p in PRODUCTS
    ]
    await update.message.reply_text("📦 Product Catalog:", reply_markup=InlineKeyboardMarkup(buttons))

# Button handler
async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data.startswith("show_"):
        prod_id = data.split("_", 1)[1]
        prod = next((x for x in PRODUCTS if x["id"] == prod_id), None)
        if not prod:
            await query.edit_message_text("❌ Product not found.")
            return
        text = f"📌 *{prod['name']}*\n💰 Price: {prod['price']} Toman"
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("🛒 Order this product", callback_data=f"order_{prod_id}")],
            [InlineKeyboardButton("⬅️ Back to Catalog", callback_data="back_catalog")]
        ])
        await query.edit_message_text(text, reply_markup=kb, parse_mode="Markdown")

    elif data == "back_catalog":
        buttons = [
            [InlineKeyboardButton(f"{p['name']} — {p['price']} Toman", callback_data=f"show_{p['id']}")]
            for p in PRODUCTS
        ]
        await query.edit_message_text("📦 Product Catalog:", reply_markup=InlineKeyboardMarkup(buttons))

    elif data.startswith("order_"):
        prod_id = data.split("_", 1)[1]
        prod = next((x for x in PRODUCTS if x["id"] == prod_id), None)
        if not prod:
            await query.edit_message_text("❌ Product not found.")
            return
        user = query.from_user
        order = {
            "user_id": user.id,
            "username": user.username,
            "first_name": user.first_name,
            "product_id": prod["id"],
            "product_name": prod["name"],
            "price": prod["price"]
        }
        save_order(order)

        msg = (
            f"✅ Your order for *{prod['name']}* has been registered.\n"
            f"💰 Price: {prod['price']} Toman\n\n"
            f"Please pay to the card below:\n"
            f"`{CARD_NUMBER}`\n\n"
            "📌 بعد از واریز، عکس فیش به همراه یوزرنیم و پسورد OSM خود را ارسال کنید."
        )
        await query.edit_message_text(msg, parse_mode="Markdown"_