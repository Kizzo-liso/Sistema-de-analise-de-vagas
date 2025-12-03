#!/bin/bash

# This script initializes the PostgreSQL database for the job market analysis project.

# Set environment variables
DB_NAME="job_market_analysis"
DB_USER="your_username"
DB_PASSWORD="your_password"
DB_HOST="localhost"
DB_PORT="5432"

# Create the database
echo "Creating database..."
psql -U $DB_USER -h $DB_HOST -p $DB_PORT -c "CREATE DATABASE $DB_NAME;"

# Run migrations (assuming alembic is set up)
echo "Running migrations..."
alembic upgrade head

# Seed initial data if necessary
echo "Seeding initial data..."
# Add commands to insert initial data here if needed

echo "Database initialization complete."