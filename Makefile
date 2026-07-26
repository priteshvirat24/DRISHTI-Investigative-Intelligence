.PHONY: help build up down restart logs demo seed test clean

help:
	@echo "DRISHTI Investigative Intelligence OS - Management Commands"
	@echo ""
	@echo "Usage:"
	@echo "  make demo     - Complete reset, start, and seed for Judge Demonstration."
	@echo "  make up       - Start all services (detached)."
	@echo "  make down     - Stop all services and remove containers."
	@echo "  make build    - Build all Docker images."
	@echo "  make logs     - Follow logs for all services."
	@echo "  make clean    - Remove all volumes and databases (DANGER)."

build:
	docker-compose -f docker-compose.prod.yml build

up:
	docker-compose -f docker-compose.prod.yml up -d

down:
	docker-compose -f docker-compose.prod.yml down

clean:
	docker-compose -f docker-compose.prod.yml down -v
	rm -f backend/synthetic_dataset.json

logs:
	docker-compose -f docker-compose.prod.yml logs -f

seed:
	@echo "Running Synthetic Data Simulator..."
	docker-compose -f docker-compose.prod.yml exec backend python scripts/generate_synthetic_data.py
	@echo "Evaluating Engine Metrics..."
	docker-compose -f docker-compose.prod.yml exec backend python scripts/evaluate.py

demo: clean build up
	@echo "Waiting for databases to initialize..."
	sleep 15
	@echo "Preloading Datathon Demonstration State..."
	$(MAKE) seed
	@echo "========================================================"
	@echo "DRISHTI DEMONSTRATION MODE READY"
	@echo "Frontend: http://localhost:3000"
	@echo "Backend API: http://localhost:8000/docs"
	@echo "Neo4j Browser: http://localhost:7474"
	@echo "========================================================"

catalyst-build:
	@echo "Packaging Docker images for Zoho Catalyst AppSail (OCI Runtime)..."
	docker build -t drishti-backend-appsail:latest -f backend/Dockerfile backend/
	@echo "Backend AppSail image built successfully."
	@echo "Building static Next.js export for Catalyst Web Client Hosting..."
	cd frontend && npm run build && npm run export
	@echo "Catalyst Web Client bundle is ready in frontend/out/"
