#!/bin/bash

# Start the backend, frontend, and database services
docker-compose up --build -d

# Wait for the database to be ready
echo "Waiting for the database to be ready..."
sleep 10

# Initialize the database
echo "Initializing the database..."
bash scripts/init_db.sh

# Tail the logs of all services
docker-compose logs -f