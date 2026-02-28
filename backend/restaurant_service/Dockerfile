FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy common utilities and service code
COPY common ./common
COPY restaurant_service ./restaurant_service

WORKDIR /app/restaurant_service

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
