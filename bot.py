import asyncio
import os  # Renderdan TOKEN ni olish uchun
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# TOKEN ni Render.com dan avtomatik oladi (GitHubga yozmaymiz!)
TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Tugmalar yaratamiz
btn1 = KeyboardButton(text="📥 DLS 2026 Yuklab olish")
btn2 = KeyboardButton(text="⚽ Eng yangi Kitlar")
btn3 = KeyboardButton(text="🌟 Kuchli o'yinchilar")
btn4 = KeyboardButton(text="ℹ️ Yordam va Yangiliklar")

# Klaviatura (2 qatorga)
keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [btn1, btn2],
        [btn3, btn4]
    ],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "<b>Salom, futbol muxlisi! ⚽</b>\n\n"
        "Men — Dream League Soccer yordamchi botingman.\n"
        "Quyidagi tugmalardan keraklisini tanlang 👇",
        reply_markup=keyboard,
        parse_mode="HTML"
    )

@dp.message(lambda msg: msg.text == "📥 DLS 2026 Yuklab olish")
async def download_handler(message: types.Message):
    await message.answer(
        "<b>DLS 2026 yuklab olish:</b>\n\n"
        "📱 Android: <a href='https://play.google.com/store/apps/details?id=com.firsttouchgames.dls7'>Google Play</a>\n"
        "🍎 iPhone: <a href='https://apps.apple.com/us/app/dream-league-soccer-2026/id1462911602'>App Store</a>",
        reply_markup=keyboard,
        parse_mode="HTML",
        disable_web_page_preview=True
    )

@dp.message(lambda msg: msg.text == "⚽ Eng yangi Kitlar")
async def kits_handler(message: types.Message):
    await message.answer(
        "<b>Eng zo'r kitlar (2025/26):</b>\n\n"
        "🔗 <a href='https://dreamkitsapp.com/kits/type/DLS26'>dreamkitsapp.com</a>\n"
        "🔗 <a href='https://kitdls.net/'>kitdls.net</a>",
        reply_markup=keyboard,
        parse_mode="HTML",
        disable_web_page_preview=True
    )

@dp.message(lambda msg: msg.text == "🌟 Kuchli o'yinchilar")
async def players_handler(message: types.Message):
    await message.answer(
        "<b>Top o'yinchilar:</b>\n\n"
        "🥇 Mbappé, Haaland, Bellingham\n"
        "🥈 Vinicius, Yamal, Palmer\n"
        "<i>Scout orqali toping!</i>",
        reply_markup=keyboard,
        parse_mode="HTML"
    )

@dp.message(lambda msg: msg.text == "ℹ️ Yordam va Yangiliklar")
async def help_handler(message: types.Message):
    await message.answer(
        "<b>Yangiliklar:</b>\n\n"
        "🔄 DLS 2026 chiqdi!\n"
        "🆕 Clans, yangi kommentariy tillari\n"
        "Savolingiz bo'lsa yozing!",
        reply_markup=keyboard,
        parse_mode="HTML"
    )

@dp.message()
async def echo_handler(message: types.Message):
    await message.answer("Tugmalardan birini bosing 👇", reply_markup=keyboard)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())