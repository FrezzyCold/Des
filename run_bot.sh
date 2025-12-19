#!/bin/bash
# Загружаем переменные из .env файла
if [ -f .env ]; then
    export $(cat .env | xargs)
fi

# Запускаем бота
python bot.py