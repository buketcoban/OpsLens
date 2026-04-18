FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chmod +x scripts/run_api.sh

EXPOSE 8000

CMD ["./scripts/run_api.sh"]
