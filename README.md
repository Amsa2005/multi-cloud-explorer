# Multi-Cloud Exploration Monitoring Using Docker, Prometheus, and Grafana

A containerized web application that simulates a multi-cloud monitoring environment locally. A Flask backend and PostgreSQL database run in isolated Docker containers, with Prometheus collecting real-time metrics and Grafana visualizing them on live dashboards.

## Aim

To build a containerized web application using Docker and explore multi-cloud monitoring concepts by integrating Prometheus for metrics collection and Grafana for real-time data visualization.

## Objectives

- Understand Docker containerization and orchestration using Docker Compose
- Deploy a Flask-based web application and database in isolated containers
- Configure Prometheus for collecting system and application metrics
- Visualize real-time performance metrics using Grafana dashboards
- Simulate a multi-cloud monitoring environment locally
  

## Tech Stack

| Tool / Technology | Purpose |
|---|---|
| Python (Flask) | Web application backend |
| PostgreSQL | Database service |
| Docker | Containerization |
| Docker Compose | Multi-container orchestration |
| Prometheus | Metrics collection |
| Grafana | Data visualization |

## Architecture

```
Flask App (web) ──exposes /metrics (port 8000)──▶ Prometheus ──▶ Grafana
      │
      └──▶ PostgreSQL (db)
```

Each service runs as an independent container on a shared Docker network, orchestrated via `docker-compose.yml` — a simplified stand-in for services distributed across a multi-cloud setup.

## Project Structure

```
multi-cloud-explorer/
├── app/
│   ├── app.py
│   └── requirements.txt
├── docker/
│   └── Dockerfile
├── monitoring/
│   └── prometheus.yml
├── docker-compose.yml
└── README.md
```

## Getting Started

### Prerequisites

- Docker & Docker Compose
- Git

### Setup

```bash
# Clone the repo
git clone https://github.com/<your-username>/multi-cloud-explorer.git
cd multi-cloud-explorer

# Build and run all services
docker compose up --build
```

### Access the services

| Service | URL | Notes |
|---|---|---|
| Flask App | http://localhost:5000 | Main web app |
| Flask Metrics | http://localhost:8000 | Raw Prometheus metrics |
| Prometheus | http://localhost:9090 | Metrics dashboard |
| Grafana | http://localhost:3000 | Login: `admin` / `admin` |

### Connect Grafana to Prometheus

1. Go to **Grafana → Connections → Data Sources → Add data source**
2. Choose **Prometheus**
3. Set URL to `http://prometheus:9090`
4. Save & Test
5. Create a dashboard → Add panel → query `request_count_total`

## Sample Output

**Database:**

![Database](screenshots/database.jpg)

**Flask app running on `localhost:5000`:**

![Flask App](screenshots/flask-app.jpg)

**Docker Desktop — all containers running:**

![Docker Desktop Containers](screenshots/docker-desktop-containers.jpg)

**Prometheus tracking `request_count_total`:**

![Prometheus Metrics](screenshots/prometheus-metrics.jpg)

**Grafana dashboard visualizing request count:**

![Grafana Dashboard_1](screenshots/grafana-dashboard-1.jpg)

![Grafana Dashboard_2](screenshots/grafana-dashboard-2.jpg)

Grafana dashboards display real-time graphs for:
- Request count growth
- CPU usage
- Memory consumption
- Garbage collection metrics

## Result

Successfully implemented a Dockerized monitoring stack for a Flask application, with Prometheus collecting live metrics and Grafana visualizing them — simulating a simplified multi-cloud monitoring environment locally.

## References

- [Docker Documentation](https://docs.docker.com)
- [Prometheus Documentation](https://prometheus.io/docs/)
- [Grafana Documentation](https://grafana.com/docs/)
- [Flask Documentation](https://flask.palletsprojects.com)
- [Prometheus Python Client](https://github.com/prometheus/client_python)
