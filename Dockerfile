FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt с.

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "bot.py"]