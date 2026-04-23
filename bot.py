import asyncio
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import FSInputFile
import yt_dlp

# ================== SETTING KAMU ==================
API_TOKEN = os.getenv("API_TOKEN")
YOUR_USER_ID = 7108431479
# ================================================

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    if message.from_user.id != YOUR_USER_ID:
        return
    await message.answer("✅ Personal Media Downloader Bot siap 24/7!\n\nHantar sebarang link video (YouTube, TikTok, IG, FB, X dll). Hanya untuk kau je.")

@dp.message()
async def handle_link(message: types.Message):
    if message.from_user.id != YOUR_USER_ID:
        return

    url = message.text.strip()
    if not url.startswith(("http://", "https://")):
        await message.answer("❌ Hantar link video yang betul.")
        return

    wait_msg = await message.answer("⏳ Sedang download... boleh ambil masa sikit.")

    ydl_opts = {
        'outtmpl': 'downloaded_%(id)s.%(ext)s',
        'format': 'bestvideo+bestaudio/best',
        'noplaylist': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        file_size_mb = os.path.getsize(filename) / (1024 * 1024)
        caption = f"✅ {info.get('title', 'Video')}"

        if file_size_mb > 49:
            await message.answer_document(FSInputFile(filename), caption=caption)
        else:
            await message.answer_video(FSInputFile(filename), caption=caption)

        os.remove(filename)

    except Exception as e:
        await message.answer(f"❌ Error: {str(e)[:200]}")
    finally:
        await wait_msg.delete()

async def main():
    print("🚀 Personal Media Downloader Bot berjalan 24/7 di Railway...")
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
