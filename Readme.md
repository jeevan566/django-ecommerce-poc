# DevOps Practise Task - Django Project

A development project showcasing a **Django + FastAPI application** with Docker, database integration, and Prometheus monitoring.  

---

## **Project Features**

- Django web application with REST APIs  
- Optional FastAPI endpoints  
- MySQL/PostgreSQL database integration  
- Dockerized development environment  
- Prometheus monitoring with `django-prometheus`  
- Easy setup with `docker-compose`  

---

## **Tech Stack**

- Python 3.11  
- Django 4.x  
- FastAPI 0.111.0  
- MySQL / PostgreSQL  
- Docker & Docker Compose  
- Prometheus monitoring  

---

## **Setup Instructions**

### **1. Clone the repository**
```bash
git clone <your-repo-url>
cd devops-practise-task


---------------------

Prometheus Integration

Django-app → http://localhost:8000
Prometheus → http://localhost:9090
Grafana → http://localhost:3000
Prometheus-logs → http://localhost:8000/metrics
Sample-Grafana-dashboard-imports-from → django-http-dashboard.json
Sample-Django-import-Dashboard-ID → 17658

---------------------


## tracking progress

** Task Progress Tracking **
========================================

**1\. Project Setup**

**Task:** Set up Django project in local and remote environments (PythonAnywhere, Docker).**Steps Taken:**

*   Created Django project and app structure.
    
*   Configured virtual environment (venv) locally.
    
*   Set up GitHub repository for version control.
    

**Issues Faced:**

*   Git push denied due to wrong GitHub account (403 error).
    

**Resolution:**

*   Verified SSH/HTTPS configuration and successfully pushed code.
    

**Outcome:** Successful Git integration and initial project setup.

**2\. Dockerization**
---------------------

**Task:** Containerize Django project for development and deployment.**Steps Taken:**

*   Created Dockerfile for Django project.
    
*   Created docker-compose.yml for services (web, db).
    
*   Built and ran containers with docker compose up -d --build.
    

**Issues Faced:**

*   Initial container failed due to missing dependencies in Dockerfile.
    

**Resolution:**

*   Added all required Python packages in Dockerfile.
    
*   Verified package versions and re-built container.
    

**Outcome:** Project successfully runs in Docker container.

**3\. Prometheus & Grafana Integration**
----------------------------------------

**Task:** Monitor Django project and Docker containers.**Steps Taken:**

*   Installed Grafana via Docker.
    
*   Configured Prometheus .yml for metrics collection.
    
*   Added Docker container logs as a data source in Grafana.
    

**Issues Faced:**

*   Grafana was not showing Docker container data initially.
    

**Resolution:**

*   Verified container metrics endpoint.
    
*   Ensured Prometheus config points to the correct Docker container targets.
    
*   Added necessary Grafana plugins for container logs.
    

**Outcome:** Grafana dashboard showing container metrics and logs.

**4\. Deployment & Testing**
----------------------------

**Task:** Deploy Django project with Docker and monitor logs.**Steps Taken:**

*   Tested Docker container locally.
    
*   Connected Grafana dashboard to Prometheus metrics.
    
*   Verified web app accessibility.
    

**Issues Faced:**

*   Some container logs missing in Grafana.
    
*   Prometheus scraping misconfigured for some endpoints.
    

**Resolution:**

*   Corrected Prometheus scrape configs.
    
*   Added new Grafana plugins to visualize logs.
    

**Outcome:** Deployment stable; monitoring and logs visible.