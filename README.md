# Stockholm Traffic Pipeline

A data pipeline for collecting and visualizing Stockholm traffic data using Trafikverket's API, PostgreSQL, and Grafana.

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- Neon database account (or any PostgreSQL database)

### Setup

1. **Clone and navigate to the project:**
   ```bash
   git clone <your-repo-url>
   cd stockholm-traffic-pipeline
   ```

2. **Copy environment file:**
   ```bash
   cp .env.example .env
   ```

3. **Configure your environment:**
   Edit `.env` with your credentials:
   ```env
   DATABASE_URL=postgresql://username:password@hostname:port/database?sslmode=require
   TRV_API_KEY=your_trafikverket_api_key_here
   ```

4. **Start services:**
   ```bash
   docker-compose up --build
   ```

5. **Initialize database:**
   ```bash
   docker-compose exec app python scripts/run_sql_file.py
   ```

6. **Run the pipeline:**
   ```bash
   docker-compose exec app python src/flows/daily_ingest.py
   ```

7. **View dashboard:**
   Open http://localhost:3000 (admin/admin)

## 📊 Services

- **Python App**: Data extraction, transformation, and loading
- **Grafana**: Data visualization dashboard
- **PostgreSQL**: Data storage (external Neon database)

## 🛠️ Development

### Run individual components:
```bash
# Test database connection
docker-compose exec app python scripts/test_connection.py

# Check database schema
docker-compose exec app python scripts/check_schema.py

# Run specific SQL files
docker-compose exec app python scripts/run_sql_file.py
```

### Stop services:
```bash
docker-compose down
```

## 📁 Project Structure

```
├── src/                    # Python application
│   ├── extract/           # Data extraction
│   ├── transform/         # Data transformation  
│   ├── load/              # Data loading
│   └── flows/             # Prefect workflows
├── sql/                   # Database schema
├── grafana/               # Grafana configuration
├── scripts/               # Utility scripts
├── docker-compose.yml     # Docker services
└── Dockerfile            # Python app container
```

## 🔧 Configuration

All configuration is done through environment variables in `.env`:

- `DATABASE_URL`: PostgreSQL connection string
- `TRV_API_KEY`: Trafikverket API key
- `GRAFANA_PASSWORD`: Grafana admin password

## 📈 Data Flow

1. **Extract**: Fetch traffic data from Trafikverket API
2. **Transform**: Normalize and clean the data
3. **Load**: Store in PostgreSQL database
4. **Visualize**: Display in Grafana dashboard

## 🚀 Run script with:
```bash
# Docker (recommended)
docker-compose exec app python src/flows/daily_ingest.py

# Local development
python -m src.flows.daily_ingest
```
