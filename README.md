<<<<<<< HEAD
# Job Market Analysis System

This project is an intelligent job-market analysis system that includes components for scraping job postings, extracting structured information, storing data in PostgreSQL, exposing a FastAPI backend, and providing a React/Next.js interactive dashboard.

## Project Structure

```
job-market-analysis
├── backend          # FastAPI backend service
│   ├── app         # Application code
│   ├── requirements.txt  # Python dependencies
│   ├── alembic     # Database migrations
│   └── Dockerfile   # Docker configuration for backend
├── scraper          # Job scraping service
│   ├── src         # Source code for scraping
│   ├── pyproject.toml  # Python project configuration
│   └── Dockerfile   # Docker configuration for scraper
├── ml              # Machine learning module
│   ├── src         # Source code for ML models
│   ├── requirements.txt  # Python dependencies
│   └── Dockerfile   # Docker configuration for ML
├── frontend        # React/Next.js frontend application
│   ├── app         # Application code
│   ├── package.json  # NPM dependencies
│   ├── tsconfig.json  # TypeScript configuration
│   └── Dockerfile   # Docker configuration for frontend
├── infra           # Infrastructure as code
│   ├── docker-compose.yml  # Docker Compose configuration
│   ├── k8s         # Kubernetes configurations
│   └── terraform    # Terraform configurations
├── scripts         # Utility scripts
├── tests           # Testing suite
├── .env.example    # Example environment variables
├── .gitignore      # Git ignore file
├── Makefile        # Makefile for project management
└── README.md       # Project documentation
```

## Features

- **Job Scraping**: Utilizes Playwright to scrape job postings from various websites.
- **Data Storage**: Stores structured job data in a PostgreSQL database.
- **FastAPI Backend**: Provides a RESTful API for interacting with job data.
- **React/Next.js Frontend**: Offers an interactive dashboard for visualizing job market trends and analytics.
- **Machine Learning**: Implements NLP techniques to extract skills and insights from job descriptions.

## Setup Instructions

1. **Clone the Repository**:
   ```
   git clone <repository-url>
   cd job-market-analysis
   ```

2. **Backend Setup**:
   - Navigate to the `backend` directory.
   - Install dependencies:
     ```
     pip install -r requirements.txt
     ```
   - Run the FastAPI application:
     ```
     uvicorn app.main:app --reload
     ```

3. **Scraper Setup**:
   - Navigate to the `scraper` directory.
   - Install dependencies:
     ```
     pip install -r pyproject.toml
     ```
   - Run the scraper:
     ```
     python src/crawler.py
     ```

4. **Machine Learning Setup**:
   - Navigate to the `ml` directory.
   - Install dependencies:
     ```
     pip install -r requirements.txt
     ```
   - Train the model:
     ```
     python src/training/train.py
     ```

5. **Frontend Setup**:
   - Navigate to the `frontend` directory.
   - Install dependencies:
     ```
     npm install
     ```
   - Start the Next.js application:
     ```
     npm run dev
     ```

6. **Run All Services**:
   - Use Docker Compose to run all services:
     ```
     docker-compose up
     ```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.
=======

>>>>>>> fd574fe76e4e5f8677856dab1204daf488bf7fb3
