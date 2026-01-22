FROM python:3.13-slim

WORKDIR /app

# Copy requirements exported for stun server
COPY stun_server/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY stun_server/app ./app

# Copy shared modules
COPY shared ./shared

ENV PYTHONPATH=/app

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
