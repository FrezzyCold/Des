import logging
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import requests
import os

# ВАЖНО: Замените 'YOUR_TELEGRAM_BOT_TOKEN' на реальный токен вашего бота
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', 'YOUR_TELEGRAM_BOT_TOKEN')

# URL сервера для загрузки файлов
UPLOAD_URL = 'http://free.cloudblaze.org:20001'

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def handle_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Обрабатывает загруженный файл и отправляет его на сервер.
    """
    user = update.effective_user
    file_id = None
    
    # Определяем тип файла (voice, audio, document, photo, video, etc.)
    if update.message.voice:
        file_id = update.message.voice.file_id
    elif update.message.audio:
        file_id = update.message.audio.file_id
    elif update.message.document:
        file_id = update.message.document.file_id
    elif update.message.video:
        file_id = update.message.video.file_id
    elif update.message.photo:
        # Берем фото самого высокого разрешения
        file_id = sorted(update.message.photo, key=lambda x: x.file_size, reverse=True)[0].file_id
    elif update.message.animation:
        file_id = update.message.animation.file_id
    else:
        await update.message.reply_text("Неизвестный тип файла.")
        return

    try:
        # Получаем объект файла через Telegram API
        file = await context.bot.get_file(file_id)
        
        # Скачиваем содержимое файла в память
        file_data = await file.download_as_bytearray()
        
        # Подготовляем имя файла
        original_filename = file.file_path.split('/')[-1] if '/' in file.file_path else file.file_path
        if '.' not in original_filename:
            # Пытаемся определить расширение по MIME-типу, если нет в имени
            if update.message.voice:
                original_filename += '.ogg'
            elif update.message.audio:
                original_filename += '.mp3'
            elif update.message.document:
                original_filename += '.bin'
            elif update.message.video:
                original_filename += '.mp4'
            elif update.message.photo:
                original_filename += '.jpg'
            elif update.message.animation:
                original_filename += '.gif'

        # Отправляем файл на сервер
        files = {'file': (original_filename, bytes(file_data))}
        response = requests.post(UPLOAD_URL, files=files)

        if response.status_code == 200:
            # Предполагаем, что сервер возвращает JSON с ключом 'url'
            try:
                data = response.json()
                link = data.get('url', 'Ссылка не найдена в ответе сервера')
            except ValueError:
                # Если ответ не JSON, возвращаем текст полностью
                link = response.text
            await update.message.reply_text(f'Файл успешно загружен. Прямая ссылка:\n{link}')
        else:
            logger.error(f"Ошибка при загрузке файла: {response.status_code}, {response.text}")
            await update.message.reply_text(f'Ошибка при загрузке файла на сервер. Код: {response.status_code}')

    except Exception as e:
        logger.error(f"Произошла ошибка: {e}")
        await update.message.reply_text(f'Произошла ошибка при обработке файла: {e}')

def main():
    """Запуск бота."""
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    # Регистрируем обработчик для любых файлов (аудио, документы, фото и т.д.)
    application.add_handler(MessageHandler(
        filters.VOICE | filters.AUDIO | filters.DOCUMENT | filters.PHOTO | filters.VIDEO | filters.ANIMATION,
        handle_file
    ))

    # Запускаем бота
    application.run_polling()

if __name__ == '__main__':
    main()