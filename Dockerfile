FROM python:3.12-slim

WORKDIR /app

# Системные зависимости
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Сначала ставим зависимости — кэш слоёв не инвалидируется
# при изменении кода, только при изменении requirements.txt
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем код проекта
COPY app/ ./app/

# По умолчанию — webhook (в продакшне). Для локальной разработки
# переопределить: docker run ... python -m app.main polling
ENV MODE=webhook
EXPOSE 8000

CMD ["python", "-m", "app.main", "webhook"]
