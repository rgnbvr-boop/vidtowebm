from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from moviepy.editor import VideoFileClip
import os

# BotFather'dan aldığın tokeni tırnak içinde buraya yaz
TOKEN = "8216904079:AAHrxG5aoZps4ems7zZDT9YMnLORByFun_g"

# Başlangıç mesajı


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Merhaba! Video gönder, sana webm formatında geri göndereyim."
    )

# Video işleme


async def handle_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    input_path = f"{user_id}_input.mp4"
    output_path = f"{user_id}_output.webm"

    # Videoyu indir
    file = await update.message.video.get_file()
    await file.download_to_drive(input_path)

    # Videoyu webm'e çevir
    clip = VideoFileClip(input_path)
    clip.write_videofile(output_path, codec="libvpx")

    # Geri gönder
    await update.message.reply_video(video=open(output_path, "rb"))

    # İşlem bitince geçici dosyaları sil
    clip.close()
    os.remove(input_path)
    os.remove(output_path)

# Botu başlat


def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.VIDEO, handle_video))
    app.run_polling()


if __name__ == "__main__":
    main()
