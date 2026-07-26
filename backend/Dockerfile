FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# Install system dependencies for build and networking
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install dependencies
COPY pyproject.toml ./
RUN pip install --upgrade pip && pip install --no-cache-dir .

# Copy application code
COPY ./app /app/app
COPY ./scripts /app/scripts

# Create a non-root user for security
RUN adduser --disabled-password --gecos '' drishti_user
USER drishti_user

EXPOSE 8000

# Entrypoint script or direct command
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
