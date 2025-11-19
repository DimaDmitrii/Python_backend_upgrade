FROM python:3.10-slim

# Установите рабочую директорию в контейнере
WORKDIR /app

# Скопируйте файл с зависимостями
COPY requirements.txt ./requirements.txt

# Установите зависимости из requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Скопируйте файлы вашего приложения
COPY . .

# Команда для запуска приложения с помощью uvicorn
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]