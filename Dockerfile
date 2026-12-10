FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN groupadd -g 1000 app && \
    useradd -u 1000 -g app -m -s /bin/bash app && \
    pip install --no-cache-dir -r requirements.txt
COPY bot.py styles.py texts.py payments.py ./
COPY characters/ ./characters/
RUN chown -R app:app /app
USER app
CMD ["python", "bot.py"]
