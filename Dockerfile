FROM python:3.14-slim

# Create working directory
WORKDIR /app

# Install build deps (optional, but useful)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy project code
COPY core /app/core
COPY auth /app/auth
COPY entrypoint.sh /app/entrypoint.sh

# Install dependencies
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

RUN chmod +x /app/entrypoint.sh

EXPOSE 8000

