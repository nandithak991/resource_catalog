# Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install uv (fast)
RUN pip install --no-cache-dir uv

# Copy dependency files first (better caching)
COPY pyproject.toml uv.lock* ./

# Install dependencies (system-wide inside container)
RUN uv pip install --system -r pyproject.toml

# Copy app code
COPY . .

EXPOSE 8080

# Run the FastAPI app
CMD ["uv", "run", "uvicorn", "resource_catalog_service.main:app", "--host", "0.0.0.0", "--port", "8080"]