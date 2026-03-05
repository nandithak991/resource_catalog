# Resource Catalog Service

This project is a small FastAPI microservice that manages a catalog of resources.
It allows users to create, list, update, retrieve, and delete resources. The service also supports pagination when listing resources.

The project includes automated tests and can be run either locally or inside a Docker container.

# Tech Stack

* Python 3.11
* FastAPI
* Uvicorn
* Pytest
* Docker
* Docker Compose

# Project Structure

resource-catalog-service
│
├─ resource_catalog_service
│   ├─ main.py
│   ├─ schemas.py
│   ├─ store.py
│   └─ routers
│       └─ resources.py
│
├─ tests
│   └─ test_api.py
│
├─ Dockerfile
├─ docker-compose.yml
├─ pyproject.toml
├─ pytest.ini
└─ README.md

# Running the Service with Docker

Make sure Docker Desktop is running.

From the project folder run:

docker compose up --build

After the service starts, it will be available at:

http://localhost:8080

You can also open the API documentation in your browser:

http://localhost:8080/docs

To stop the service:

docker compose down

# Running Tests

To run the automated tests:

uv run pytest

Expected output:

3 passed

# Example API Requests

These example commands can be used to quickly verify the API.

## 1. Health Check

curl http://localhost:8080/health

Example response:

{"status":"ok"}


## 2. List Resources

curl "http://localhost:8080/catalog/v1/resources?_page=1&_items_per_page=10"

Example response:

{
  "page": {
    "total_items": 1,
    "items_per_page": 10,
    "total_pages": 1,
    "current_page": 1,
    "has_next": false,
    "has_previous": false
  },
  "items": [...]
}

# Notes

* The service uses a simple in-memory data store(Dictionary).
* Pagination parameters are `_page` and `_items_per_page`.
* Invalid pagination values return a 400 error.

# Summary

This project provides:

* A FastAPI microservice
* CRUD operations for resources
* Pagination support
* Automated tests using pytest
* Docker container setup
* Clear instructions and example curl commands to verify the API
