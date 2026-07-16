import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# Telegram BotFather bergan tokenni shu yerga yozing
API_TOKEN = "@BotFather"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Bosh menyu tugmalari
def get_main_menu():
    kb = [
        [KeyboardButton(text="🍽 Menyur va Narxlar")],
        [KeyboardButton(text="📍 Bizning Lokatsiya"), KeyboardButton(text="📞 Aloqa")]
    ]
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)

# /start bosilganda ishlaydigan bo'lim
@dp.message(CommandStart())
async def send_welcome(message: types.Message):
    photo_url = "https://images.unsplash.com/photo-1554118811-1e0d58224f24?q=80&w=1000"
    await message.answer_photo(
        photo=photo_url,
        caption=(
            "👋 **Umid Cafe botiga xush kelibsiz!**\n\n"
            "Sizga qanday yordam bera olamiz? Quyidagi menyudan o'zingizga kerakli bo'limni tanlang 👇"
        ),
        reply_markup=get_main_menu(),
        parse_mode="Markdown"
    )

# Menyular va narxlar
@dp.message(lambda message: message.text == "🍽 Menyur va Narxlar")
async def show_menu(message: types.Message):
    menu_text = (
        "🍔 **Bizning Menyur va Narxlar:**\n\n"
        "🔸 **Gamburger** — 25 000 so'm\n"
        "🔸 **Chizburger** — 28 000 so'm\n"
        "🔸 **Lavash (mol go'shtli)** — 30 000 so'm\n"
        "🔸 **Katta pitsa** — 75 000 so'm\n"
        "🔸 **Coca-Cola 0.5l** — 8 000 so'm\n\n"
        "✨ Yoqimli ishtaha tilaymiz!"
    )
    await message.answer(menu_text, parse_mode="Markdown")

# Lokatsiya yuborish
@dp.message(lambda message: message.text == "📍 Bizning Lokatsiya")
async def send_location(message: types.Message):
    await message.answer("📍 **Bizning manzilimiz:** Toshkent sh., Chilonzor tumani, 9-kvartal")
    latitude = 41.2778
    longitude = 69.2185
    await message.answer_location(latitude=latitude, longitude=longitude)

# Aloqa va admin
@dp.message(lambda message: message.text == "📞 Aloqa")
async def send_contact(message: types.Message):
    contact_text = (
        "📞 **Aloqa ma'lumotlari:**\n\n"
        "☎️ Telefon: +998 90 123 45 67\n"
        "✍️ Admin: @umid_cafe_admin\n"
        "⏰ Ish vaqti: 09:00 dan 23:00 gacha"
    )
    await message.answer(contact_text, parse_mode="Markdown")

async def main():
    print("Bot ishlamoqda...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
