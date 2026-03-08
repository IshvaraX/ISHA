# AI-Controlled Infrastructure Manager

## Development Guide & Learning Roadmap

---

# Table of Contents

1. Project Overview
2. System Architecture
3. Core Components
4. Technology Stack
5. Learning Path
6. Development Phases
7. Key Design Patterns
8. Testing Strategy
9. Deployment and Operations
10. Troubleshooting Guide

---

# 1. Project Overview

## Goal

Build a system that automatically **observes, analyzes, and manages infrastructure** such as virtual machines and hosts.

The system follows a simple operational loop:

**Observe → Decide → Act**

The current phase focuses on **observation and monitoring**.

---

## Core Features

• Automatic infrastructure discovery
• VM and host monitoring
• Resource usage metrics
• API access to infrastructure state
• Web dashboard visualization
• Modular architecture for future AI automation

---

## Business Value

• Reduce manual infrastructure monitoring
• Enable automated scaling decisions
• Improve system reliability
• Provide centralized infrastructure visibility

---

# 2. System Architecture

## High Level Architecture

```mermaid
flowchart TB

subgraph Frontend
A[Dashboard]
B[API Client]
C[CLI Tool]
end

subgraph API Layer
D[FastAPI Server]
end

subgraph Core Services
E[Collector Service]
F[Analyzer Service]
G[Actor Service]
H[Redis Queue]
end

subgraph Data Layer
I[PostgreSQL]
J[Redis Cache]
end

subgraph Infrastructure
K[Proxmox Cluster]
L[AWS EC2]
M[GCP Compute]
end

A --> D
B --> D
C --> D

D --> E
D --> F
D --> G

E --> H
F --> H
G --> H

H --> I
H --> J

E --> K
E --> L
E --> M
```

---

## Data Flow

```mermaid
flowchart LR

A[Infrastructure] --> B[Collector]
B --> C[Database]
C --> D[API]
D --> E[Dashboard]
```

Steps:

1. Collectors query infrastructure APIs
2. Data is stored in the database
3. API exposes the information
4. Dashboard visualizes infrastructure state

---

# 3. Core Components

## Configuration Module

Purpose: manage configuration centrally.

Example structure:

```
config/
    settings.py
```

Example configuration class:

```python
class Settings(BaseSettings):

    database_url: str
    redis_url: str

    proxmox_host: str
    proxmox_user: str

    collect_interval: int = 60
```

Concepts learned:

• environment variables
• configuration validation
• secure credential storage

---

## Database Models

Database structure:

```mermaid
erDiagram

PROVIDER ||--o{ HOST : contains
HOST ||--o{ VM : runs
VM ||--o{ METRIC : generates

PROVIDER {
string id
string name
string type
}

HOST {
string id
string provider_id
string name
string status
int cpu_total
int memory_total
}

VM {
string id
string host_id
string name
string status
int vcpus
int memory
}

METRIC {
string vm_id
string metric_type
float value
datetime timestamp
}
```

Concepts learned:

• relational database design
• entity relationships
• indexing and performance

---

## Proxmox Collector

The collector retrieves infrastructure data.

Collector workflow:

```mermaid
flowchart TD

A[Start Collection] --> B[Fetch Nodes]
B --> C[Fetch VMs]
C --> D[Fetch Metrics]
D --> E[Transform Data]
E --> F[Store in Database]
```

Example method structure:

```python
async def collect_vms():

    nodes = await get_nodes()

    for node in nodes:

        vms = await fetch_vms(node)

        for vm in vms:
            status = await get_vm_status(vm)
            transform_vm(vm, status)

    return vm_list
```

Concepts learned:

• async programming
• API integration
• error handling
• data transformation

---

## Collector Service

Runs collectors continuously.

Service loop:

```mermaid
flowchart TD

A[Start Service]
A --> B[Collect Hosts]
B --> C[Collect VMs]
C --> D[Collect Metrics]
D --> E[Store Data]
E --> F[Wait Interval]
F --> B
```

Example loop:

```python
async def collect_loop():

    while running:

        vms = await collector.collect_vms()
        await store_vms(vms)

        await asyncio.sleep(interval)
```

Concepts learned:

• background services
• async loops
• service orchestration

---

## API Layer

REST API exposes infrastructure data.

Endpoints:

```
GET /health
GET /api/v1/vms
GET /api/v1/vms/{id}
GET /api/v1/hosts
GET /api/v1/dashboard
```

Example response model:

```python
class VMResponse(BaseModel):

    id: str
    name: str
    status: str
    vcpus: int
    memory: int
    cpu_usage: float
```

Concepts learned:

• REST API design
• request validation
• response models

---

## Dashboard

The dashboard visualizes system state.

Dashboard layout:

```mermaid
flowchart TB

A[Navbar]
B[VM Statistics]
C[CPU Chart]
D[Resource Pie Chart]
E[VM Table]

A --> B
A --> C
A --> D
A --> E
```

Dashboard features:

• auto refresh
• live infrastructure stats
• resource charts
• VM list

Technologies used:

HTML
CSS
JavaScript
Chart libraries

---

# 4. Technology Stack

## Backend

Python
FastAPI
SQLAlchemy
Pydantic
Async database drivers

Purpose:

• high performance APIs
• type validation
• async operations

---

## Frontend

HTML
CSS
JavaScript
Chart visualization libraries

Purpose:

• lightweight dashboard
• real time monitoring

---

## Infrastructure

Proxmox virtualization
PostgreSQL database
Redis cache
Docker containers

Purpose:

• scalable architecture
• persistent storage
• service orchestration

---

# 5. Learning Path

## Phase 1 – Python Fundamentals

Topics:

• Python syntax
• data structures
• virtual environments
• error handling

---

## Phase 2 – Databases

Topics:

• relational database design
• SQL queries
• indexing
• migrations

---

## Phase 3 – APIs

Topics:

• REST architecture
• HTTP methods
• API validation
• pagination

---

## Phase 4 – Infrastructure Integration

Topics:

• infrastructure APIs
• async programming
• monitoring systems

---

## Phase 5 – Frontend Visualization

Topics:

• HTML layouts
• responsive design
• JavaScript async calls
• charts and dashboards

---

## Phase 6 – DevOps

Topics:

• containerization
• deployment pipelines
• monitoring
• backups

---

# 6. Development Phases

## Phase 1 — Observer

Goal: monitor infrastructure.

Deliverables:

• working collectors
• database state storage
• monitoring dashboard

Success criteria:

• infrastructure collected every minute
• dashboard shows live data

---

## Phase 2 — Advisor

Goal: add intelligence.

Features:

• anomaly detection
• predictive scaling
• automated alerts

---

## Phase 3 — Actor

Goal: autonomous actions.

Features:

• automatic VM scaling
• self-healing infrastructure
• cost optimization

---

# 7. Key Design Patterns

## Configuration Pattern

Separate configuration from application logic.

Benefits:

• secure credentials
• environment portability

---

## Repository Pattern

Encapsulate database operations.

Benefits:

• cleaner code
• easier testing

---

## Dependency Injection

Inject dependencies rather than hardcoding them.

Benefits:

• modular architecture
• easier unit testing

---

## DTO Pattern

Control API responses with response models.

Benefits:

• consistent APIs
• safe data exposure

---

# 8. Testing Strategy

## Unit Tests

Test small components.

Example:

```
test collectors
test API endpoints
test database models
```

---

## Integration Tests

Verify that services work together.

Examples:

• collector storing VM data
• API reading stored data

---

## End-to-End Tests

Test the complete workflow.

```
Infrastructure → Collector → Database → API → Dashboard
```

---

# 9. Deployment and Operations

## Development Setup

Steps:

1. clone repository
2. install dependencies
3. configure environment variables
4. start containers

```
docker compose up
```

---

## Production Deployment

Requirements:

• secure secrets
• database backups
• monitoring tools
• logging system

---

## Monitoring Metrics

Monitor:

• collector health
• API latency
• database connections
• VM counts

---

# 10. Troubleshooting Guide

## Collector Connection Failure

Check:

• infrastructure host reachable
• API credentials valid
• correct network ports

---

## Database Errors

Check:

• database service running
• connection string valid
• container network connectivity

---

## Dashboard Empty

Check:

• collector logs
• API health endpoint
• database data availability

---

# Conclusion

This system demonstrates a modern infrastructure platform architecture combining:

• async backend services
• scalable APIs
• real-time monitoring dashboards
• containerized deployment

By building this project, developers gain experience in:

• system architecture
• infrastructure monitoring
• backend APIs
• database design
• containerized deployment

The platform can evolve from a monitoring system into a fully autonomous **AI-driven infrastructure manager**.

---