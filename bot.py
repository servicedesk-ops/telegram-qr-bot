import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import cv2

TOKEN = "8149915539:AAFOOwulPBDRxpTz_HAeWM6HibgaiTqgIwk"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Hi! Send me a QR image, I will decode it for you.")

# Handle only QR images
async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    photo_file = await update.message.photo[-1].get_file()
    await photo_file.download_to_drive("qr.png")

    img = cv2.imread("qr.png")
    detector = cv2.QRCodeDetector()
    data, bbox, _ = detector.detectAndDecode(img)

    if data:
        await update.message.reply_text(f"🔍 Decoded QR: {data}")
    else:
        await update.message.reply_text("❌ Could not decode the QR code.")

def main():
    app = Application.builder().token(TOKEN).build()

    # Only start command
    app.add_handler(CommandHandler("start", start))

    # Only photo messages (QR) will be processed
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))

    app.run_polling()

if __name__ == "__main__":
    main()

