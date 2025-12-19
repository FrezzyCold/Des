#!/usr/bin/env python3
"""
Запуск Telegram-бота для загрузки файлов
"""
import os
import sys
from dotenv import load_dotenv

# Загружаем переменные окружения из .env файла
load_dotenv()

# Проверяем наличие токена
token = os.getenv('TELEGRAM_BOT_TOKEN')
if not token:
    print("Ошибка: TELEGRAM_BOT_TOKEN не найден в .env файле")
    sys.exit(1)

# Импортируем бота после проверки токена
try:
    import bot  # импортируем файл с ботом
except ImportError as e:
    print(f"Ошибка импорта: {e}")
    sys.exit(1)

if __name__ == "__main__":
    print("Запуск Telegram-бота...")
    print("Бот готов к приему файлов!")
    
    # Запускаем polling
    try:
        bot.bot.polling(none_stop=True)
    except KeyboardInterrupt:
        print("\nБот остановлен пользователем")
    except Exception as e:
        print(f"Ошибка при работе бота: {e}")