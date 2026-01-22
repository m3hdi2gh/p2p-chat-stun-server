FROM python:3.13-slim

WORKDIR /app

# Copy requirements exported for peer
COPY peer/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy peer code
COPY peer/app ./peer/app

# Copy shared modules
COPY shared ./shared

ENV PYTHONPATH=/app

CMD ["python", "-m", "peer.app.main"]
