I'll create a comprehensive PDF guide that breaks down the entire application architecture, components, and learning topics for your team. This will serve as both a technical documentation and a learning roadmap.

```markdown
# AI-Controlled Infrastructure Manager
## Comprehensive Development Guide & Learning Path

---

# Table of Contents

1. **Project Overview**
2. **System Architecture**
3. **Component Deep Dives**
4. **Technology Stack Explained**
5. **Learning Path & Topics**
6. **Development Phases**
7. **Code Walkthrough**
8. **Best Practices & Patterns**
9. **Testing Strategy**
10. **Deployment & Operations**

---

# 1. Project Overview

## What We're Building
An AI-controlled Virtual Machine and Infrastructure Management System that autonomously observes, analyzes, and manages cloud infrastructure.

## Core Philosophy
- **Observe** → **Decide** → **Act**
- Start with observation, gradually add intelligence
- Keep humans in the loop for critical decisions
- Build for extensibility from day one

## Business Value
- Automated infrastructure management
- Predictive scaling and cost optimization
- Reduced manual intervention
- Intelligent alerting and self-healing

---

# 2. System Architecture

## High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        Frontend Layer                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Dashboard  │  │   API Client │  │   CLI Tool   │      │
│  │   (HTML/JS)  │  │   (Any HTTP) │  │   (Future)   │      │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘      │
└─────────┼─────────────────┼─────────────────┼──────────────┘
          │                 │                 │
┌─────────┼─────────────────┼─────────────────┼──────────────┐
│         ▼                 ▼                 ▼              │
│  ┌───────────────────────────────────────────────────┐    │
│  │                    API Layer                        │    │
│  │                 (FastAPI Server)                     │    │
│  │  - REST Endpoints    - Request Validation          │    │
│  │  - Authentication    - Rate Limiting               │    │
│  └───────────────────────┬───────────────────────────┘    │
│                          │                                  │
│  ┌───────────────────────▼───────────────────────────┐    │
│  │                 Core Services                        │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │    │
│  │  │  Collector   │  │   Analyzer   │  │  Actor   │ │    │
│  │  │   Service    │  │   Service    │  │ Service  │ │    │
│  │  └──────┬───────┘  └──────┬───────┘  └────┬─────┘ │    │
│  │         │                 │                │       │    │
│  │  ┌──────▼─────────────────▼────────────────▼─────┐ │    │
│  │  │              Message Queue (Redis)              │ │    │
│  │  └───────────────────┬───────────────────────────┘ │    │
│  └───────────────────────┼───────────────────────────┘    │
│                          │                                  │
│  ┌───────────────────────▼───────────────────────────┐    │
│  │                 Data Layer                           │    │
│  │  ┌──────────────┐  ┌──────────────┐                │    │
│  │  │  PostgreSQL  │  │    Redis     │                │    │
│  │  │  (State)     │  │   (Cache)    │                │    │
│  │  └──────────────┘  └──────────────┘                │    │
│  └───────────────────────────────────────────────────┘    │
│                          │                                  │
│  ┌───────────────────────▼───────────────────────────┐    │
│  │              Infrastructure Layer                    │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────┐ │    │
│  │  │   Proxmox    │  │     AWS      │  │   GCP    │ │    │
│  │  │   Cluster    │  │    EC2       │  │  Compute │ │    │
│  │  └──────────────┘  └──────────────┘  └──────────┘ │    │
│  └───────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

## Component Interaction Flow

```
┌─────────┐     ┌─────────┐     ┌─────────┐     ┌─────────┐
│Proxmox  │────▶│Collector│────▶│Postgres │────▶│  API    │
│Cluster  │     │Service  │     │Database │     │ Server  │
└─────────┘     └─────────┘     └─────────┘     └────┬────┘
                                                    │
┌─────────┐     ┌─────────┐     ┌─────────┐         │
│Browser  │◀────│Dashboard│◀────│  Redis  │◀────────┘
│Client   │     │  HTML   │     │  Cache  │
└─────────┘     └─────────┘     └─────────┘
```

---

# 3. Component Deep Dives

## Component 1: Configuration Module (`config/settings.py`)

### Purpose
Centralized configuration management using environment variables.

### Key Concepts to Learn
- **Pydantic Settings**: Type-safe configuration management
- **Environment Variables**: 12-factor app methodology
- **Configuration Validation**: Ensuring required values exist

### Code Structure
```python
class Settings(BaseSettings):
    # Database settings
    database_url: str
    redis_url: str
    
    # Provider credentials  
    proxmox_host: Optional[str]
    aws_access_key_id: Optional[str]
    
    # Collection intervals
    collect_interval: int = 60
    
    model_config = ConfigDict(env_file=".env")
```

### Learning Topics
- ✅ Environment-based configuration
- ✅ Type hints and validation
- ✅ Secure credential management
- ✅ Configuration inheritance

---

## Component 2: Database Models (`storage/models.py`)

### Purpose
Define the data structure for infrastructure state storage.

### Entity Relationship Diagram

```
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│  Provider   │       │    Host     │       │     VM      │
│─────────────│       │─────────────│       │─────────────│
│ id          │──────▶│ id          │──────▶│ id          │
│ name        │       │ provider_id │       │ host_id     │
│ type        │       │ name        │       │ name        │
│ config(JSON)│       │ status      │       │ status      │
│ status      │       │ cpu_total   │       │ vcpus       │
└─────────────┘       │ memory_total│       │ memory      │
                      │ location    │       │ ip_addresses│
                      └─────────────┘       │ cpu_usage   │
                                            │ memory_usage│
                                            └─────────────┘
                                                   │
                                            ┌─────────────┐
                                            │   Metrics   │
                                            │─────────────│
                                            │ vm_id       │
                                            │ metric_type │
                                            │ value       │
                                            │ timestamp   │
                                            └─────────────┘
```

### Key SQLAlchemy Concepts
- **Declarative Base**: Base class for all models
- **Relationships**: One-to-many, many-to-one
- **Column Types**: String, Integer, Float, JSON, DateTime
- **Indexes**: For performance optimization

### Learning Topics
- ✅ ORM (Object-Relational Mapping)
- ✅ Database design patterns
- ✅ Relationship mapping
- ✅ JSON field usage for flexible schemas
- ✅ Timestamp management

---

## Component 3: Proxmox Collector (`collectors/proxmox/collector.py`)

### Purpose
Connect to Proxmox VE API and collect infrastructure data.

### Collector Architecture

```
┌─────────────────────────────────────────────────┐
│                Collector Base                     │
├─────────────────────────────────────────────────┤
│ + connect()                                       │
│ + collect_nodes()                                 │
│ + collect_vms()                                   │
│ + collect_metrics()                               │
└─────────────────────────────────────────────────┘
                       ▲
                       │
┌─────────────────────────────────────────────────┐
│            ProxmoxCollector                        │
├─────────────────────────────────────────────────┤
│ - proxmox: ProxmoxAPI                             │
│ - host: str                                        │
│ - user: str                                        │
│ - password: str                                    │
├─────────────────────────────────────────────────┤
│ + connect()                                        │
│ + collect_nodes() async                            │
│ + collect_vms() async                              │
│ + collect_metrics() async                          │
│ - _parse_node_data()                               │
│ - _parse_vm_data()                                 │
└─────────────────────────────────────────────────┘
```

### Key Concepts
- **Asynchronous Programming**: Using `async/await` for I/O operations
- **API Integration**: Working with third-party APIs
- **Error Handling**: Robust exception management
- **Data Transformation**: Converting API responses to our data model

### Code Walkthrough
```python
async def collect_vms(self, node: str = None) -> List[Dict[str, Any]]:
    """Collect all VMs from specified node or all nodes"""
    # 1. Get list of nodes to scan
    nodes = await self._get_nodes(node)
    
    # 2. For each node, fetch VMs
    for node in nodes:
        # Run in thread pool to avoid blocking
        vms = await loop.run_in_executor(
            None, 
            lambda: self.proxmox.nodes(node).qemu.get()
        )
        
        # 3. For each VM, get detailed status
        for vm in vms:
            status = await self._get_vm_status(node, vm['vmid'])
            
            # 4. Transform to our data model
            vm_data = self._transform_vm_data(vm, status)
            vms.append(vm_data)
    
    return vms
```

### Learning Topics
- ✅ Asynchronous Python programming
- ✅ REST API integration
- ✅ Thread pool execution for blocking calls
- ✅ Data transformation patterns
- ✅ Error handling and retry logic
- ✅ Logging and debugging

---

## Component 4: Collector Service (`core/collector_service.py`)

### Purpose
Orchestrate multiple collectors and manage the collection lifecycle.

### Service Architecture

```
┌─────────────────────────────────────────────────┐
│              CollectorService                      │
├─────────────────────────────────────────────────┤
│ - collectors: Dict[str, BaseCollector]            │
│ - db_pool: asyncpg.Pool                           │
│ - redis: Redis                                     │
│ - running: bool                                    │
├─────────────────────────────────────────────────┤
│ + initialize() async                               │
│ + start_collection() async                         │
│ + stop() async                                     │
│ - _collect_hosts_loop() async                      │
│ - _collect_vms_loop() async                        │
│ - _collect_metrics_loop() async                    │
│ - _store_hosts() async                             │
│ - _store_vms() async                               │
│ - _store_metrics() async                           │
└─────────────────────────────────────────────────┘
```

### Key Design Patterns
- **Service Pattern**: Long-running background service
- **Producer-Consumer**: Collectors produce data, service consumes
- **Repository Pattern**: Data storage abstraction
- **Circuit Breaker**: Handle provider failures gracefully

### Collection Loops
```python
async def _collect_vms_loop(self):
    """Periodically collect VM data"""
    interval = self.settings.collect_interval_vm
    
    while self.running:
        try:
            # Collect from all providers
            for collector in self.collectors.values():
                vms = await collector.collect_vms()
                await self._store_vms(vms)
                
        except Exception as e:
            logger.error(f"Collection error: {e}")
            
        await asyncio.sleep(interval)
```

### Learning Topics
- ✅ Background task management
- ✅ Database connection pooling
- ✅ Redis caching strategies
- ✅ Graceful shutdown handling
- ✅ Error recovery patterns
- ✅ Logging and monitoring

---

## Component 5: API Layer (`api/main.py`)

### Purpose
Provide RESTful interface to query infrastructure data.

### API Endpoints

```
GET    /health                    # Service health check
GET    /api/v1/vms                 # List all VMs
GET    /api/v1/vms/{id}            # Get specific VM
GET    /api/v1/vms/{id}/metrics    # Get VM metrics
GET    /api/v1/hosts               # List all hosts
GET    /api/v1/hosts/{id}          # Get specific host
GET    /api/v1/dashboard/summary   # Dashboard stats
```

### FastAPI Features Used
- **Automatic OpenAPI docs**: `/docs` endpoint
- **Request validation**: Pydantic models
- **Dependency injection**: Database sessions
- **Async support**: Native async/await
- **Type hints**: Automatic response models

### Response Model Example
```python
class VMResponse(BaseModel):
    id: str
    name: str
    status: str
    vcpus: int
    memory: int
    cpu_usage: float
    ip_addresses: List[str]
    last_seen: datetime
    
    class Config:
        from_attributes = True  # Enable ORM mode
```

### Learning Topics
- ✅ REST API design principles
- ✅ FastAPI framework
- ✅ Request/response validation
- ✅ Database query optimization
- ✅ Pagination implementation
- ✅ API documentation (OpenAPI/Swagger)

---

## Component 6: Dashboard (`dashboard/index.html`)

### Purpose
Real-time visualization of infrastructure state.

### Dashboard Components

```
┌─────────────────────────────────────────────────┐
│                   Navbar                           │
│  Logo                    Connection Status       │
├─────────────────────────────────────────────────┤
│                                                 │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐ │
│  │ Total   │ │ Running │ │ Active  │ │ Avg CPU │ │
│  │ VMs: 24 │ │ VMs: 18 │ │Hosts: 5 │ │   42%   │ │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘ │
│                                                 │
│  ┌─────────────────┐    ┌─────────────────┐    │
│  │   CPU Chart     │    │  Resource Pie   │    │
│  │   (Bar Chart)   │    │    (Doughnut)   │    │
│  └─────────────────┘    └─────────────────┘    │
│                                                 │
│  ┌─────────────────────────────────────────┐   │
│  │          VM List Table                   │   │
│  │  Name │ Status │ CPU │ Memory │ IP      │   │
│  │  ...  │  ...   │ ... │  ...   │ ...     │   │
│  └─────────────────────────────────────────┘   │
│                                                 │
│  Last Updated: 2024-01-15 10:30:45             │
└─────────────────────────────────────────────────┘
```

### Technologies Used
- **HTML5**: Structure
- **CSS3**: Styling with Flexbox/Grid
- **JavaScript**: Dynamic updates
- **Chart.js**: Data visualization
- **Axios**: API calls

### Key Features
- Auto-refresh every 5 seconds
- Real-time status indicators
- Interactive charts
- Responsive design
- Error handling with visual feedback

### Learning Topics
- ✅ Modern HTML/CSS layout techniques
- ✅ JavaScript async/await with Axios
- ✅ Chart.js for data visualization
- ✅ Real-time UI updates
- ✅ Error state handling
- ✅ Responsive web design

---

## Component 7: Docker Configuration

### Multi-Container Architecture

```
┌─────────────────────────────────────────────────┐
│                   Docker Compose                   │
├─────────────────────────────────────────────────┤
│                                                   │
│  ┌──────────────┐      ┌──────────────┐         │
│  │  postgres:15 │◄────▶│   redis:7    │         │
│  │   (Database) │      │   (Cache)    │         │
│  └──────────────┘      └──────────────┘         │
│         ▲                      ▲                 │
│         │                      │                 │
│  ┌──────────────┐      ┌──────────────┐         │
│  │  collector   │─────▶│     api      │         │
│  │   (Python)   │      │   (FastAPI)  │         │
│  └──────────────┘      └──────────────┘         │
│                                   │              │
│                            ┌──────▼──────┐      │
│                            │  dashboard  │      │
│                            │   (nginx)   │      │
│                            └─────────────┘      │
│                                                   │
└─────────────────────────────────────────────────┘
```

### Docker Concepts
- **Containerization**: Packaging apps with dependencies
- **Multi-stage builds**: Optimized images
- **Service discovery**: Container communication
- **Volume management**: Persistent data
- **Health checks**: Service monitoring

### Learning Topics
- ✅ Docker fundamentals
- ✅ Docker Compose orchestration
- ✅ Container networking
- ✅ Volume management
- ✅ Environment variable passing
- ✅ Health check implementation

---

# 4. Technology Stack Explained

## Backend Technologies

| Technology | Purpose | Why We Chose It |
|------------|---------|-----------------|
| **Python 3.11+** | Primary language | Great async support, rich ecosystem |
| **FastAPI** | API framework | High performance, auto-docs, type hints |
| **SQLAlchemy** | ORM | Powerful, async support, migration ready |
| **Alembic** | Migrations | Version control for database schema |
| **Pydantic** | Data validation | Type safety, JSON schema generation |
| **AsyncPG** | PostgreSQL driver | Fast async database access |
| **Redis-py** | Caching | Async support, simple API |

## Frontend Technologies

| Technology | Purpose | Why We Chose It |
|------------|---------|-----------------|
| **HTML5/CSS3** | Structure/Style | Universal, no build step needed |
| **Vanilla JS** | Interactivity | No framework overhead, easy to learn |
| **Chart.js** | Visualization | Simple, beautiful, responsive |
| **Axios** | HTTP client | Promise-based, browser compatible |

## Infrastructure Technologies

| Technology | Purpose | Why We Chose It |
|------------|---------|-----------------|
| **Proxmox VE** | Virtualization | Open-source, powerful API |
| **PostgreSQL** | Database | ACID compliant, JSON support |
| **Redis** | Cache/Queue | In-memory, pub/sub capabilities |
| **Docker** | Containerization | Consistency across environments |
| **Docker Compose** | Orchestration | Simple multi-container management |

---

# 5. Learning Path & Topics

## Phase 1: Foundation (Week 1-2)

### Python Fundamentals
```
□ Python syntax and data structures
□ Type hints and annotations
□ Virtual environments (venv)
□ Package management (pip)
□ File I/O and exception handling
```

### Async Programming
```
□ Understanding async/await
□ Event loops
□ Coroutines vs threads
□ Async context managers
□ Task groups and gathering
```

### Git & Version Control
```
□ Basic git commands
□ Branching strategies
□ Commit best practices
□ Pull requests and code review
□ Git workflow for teams
```

## Phase 2: Database & Storage (Week 3-4)

### SQLAlchemy ORM
```
□ Declarative base models
□ Relationships (one-to-many, many-to-many)
□ Querying and filtering
□ Eager vs lazy loading
□ Session management
□ Async SQLAlchemy
```

### PostgreSQL
```
□ Installation and setup
□ Basic SQL commands
□ Indexes and performance
□ JSON fields
□ Connection pooling
□ Backup and restore
```

### Alembic Migrations
```
□ Setting up Alembic
□ Auto-generating migrations
□ Manual migration editing
□ Version control for schema
□ Downgrade strategies
```

## Phase 3: API Development (Week 5-6)

### FastAPI Framework
```
□ Path operations
□ Request/response models
□ Dependency injection
□ Middleware
□ Background tasks
□ WebSocket support (optional)
□ OpenAPI documentation
```

### RESTful Design
```
□ Resource naming conventions
□ HTTP methods (GET, POST, PUT, DELETE)
□ Status codes
□ Error handling
□ Pagination strategies
□ Filtering and sorting
□ API versioning
```

### Data Validation
```
□ Pydantic models
□ Field validation
□ Custom validators
□ Nested models
□ Union types
□ JSON schema generation
```

## Phase 4: Infrastructure Integration (Week 7-8)

### API Integration
```
□ REST client libraries
□ Authentication methods
□ Rate limiting handling
□ Retry strategies
□ Timeout management
□ Error response handling
```

### Proxmox VE
```
□ Proxmox architecture
□ API endpoints
□ Authentication
□ VM management
□ Node management
□ Storage management
```

### Async I/O Patterns
```
□ Thread pool for blocking calls
□ Semaphores for rate limiting
□ Timeouts and cancellation
□ Graceful degradation
□ Circuit breaker pattern
□ Bulkhead pattern
```

## Phase 5: Frontend Development (Week 9-10)

### HTML/CSS
```
□ Semantic HTML
□ CSS selectors
□ Flexbox layout
□ CSS Grid
□ Responsive design
□ CSS variables
□ Animations
```

### JavaScript
```
□ ES6+ features
□ DOM manipulation
□ Event handling
□ Promises and async/await
□ Fetch API / Axios
□ Error handling
□ Local storage
```

### Data Visualization
```
□ Chart.js basics
□ Chart types (bar, line, pie)
□ Dynamic data updates
□ Chart configuration
□ Responsive charts
□ Custom tooltips
□ Animation options
```

## Phase 6: Containerization & DevOps (Week 11-12)

### Docker
```
□ Dockerfile syntax
□ Image layering
□ Build context
□ Multi-stage builds
□ Volume management
□ Network configuration
□ Docker Compose
□ Container registry
```

### Deployment
```
□ Environment configuration
□ Secrets management
□ Logging setup
□ Monitoring basics
□ Health checks
□ Backup strategies
□ Rollback procedures
```

## Phase 7: Advanced Topics (Ongoing)

### Testing
```
□ Unit testing (pytest)
□ Integration tests
□ Mocking external services
□ Test fixtures
□ Coverage reporting
□ Performance testing
```

### Security
```
□ API authentication
□ JWT tokens
□ Rate limiting
□ SQL injection prevention
□ XSS protection
□ CORS configuration
□ Secret rotation
```

### Performance
```
□ Query optimization
□ Caching strategies
□ Connection pooling
□ Lazy loading optimization
□ Database indexing
□ API response compression
□ CDN integration
```

---

# 6. Development Phases

## Phase 1: The Observer (Current)
**Goal**: Build the perception layer

### Tasks
```
□ Set up project structure
□ Create configuration module
□ Design database schema
□ Implement Proxmox collector
□ Build collector service
□ Create API endpoints
□ Develop basic dashboard
□ Dockerize all components
```

### Deliverables
```
✓ Working collector service
✓ Database with current state
✓ REST API for data access
✓ Real-time dashboard
✓ Docker composition
```

### Success Criteria
- Collects data from Proxmox every 60 seconds
- Stores data in PostgreSQL
- API responds in < 100ms
- Dashboard updates automatically
- All components run in Docker

## Phase 2: The Advisor (Next)
**Goal**: Add intelligence and predictions

### Planned Features
```
□ Anomaly detection
□ Predictive analytics
□ Resource forecasting
□ Alert generation
□ Recommendation engine
□ Natural language interface
□ Human-in-the-loop approval
```

### Learning Topics
- Machine learning basics
- Time series analysis
- Anomaly detection algorithms
- Alert correlation
- Natural language processing
- WebSocket for real-time

## Phase 3: The Actor (Future)
**Goal**: Autonomous actions

### Planned Features
```
□ Automated scaling
□ Self-healing actions
□ Policy enforcement
□ Cost optimization
□ Disaster recovery
□ Full autonomy mode
```

### Learning Topics
- Reinforcement learning
- Policy as code
- Infrastructure as Code (IaC)
- Cloud provider APIs
- Rollback strategies
- Chaos engineering

---

# 7. Code Walkthrough

## Key Code Patterns Explained

### Pattern 1: Configuration Management
```python
# Why this pattern?
# - Separates config from code
# - Type safe with validation
# - Works in any environment

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """All configuration in one place"""
    database_url: str
    api_key: str
    
    class Config:
        env_file = ".env"  # Load from file
        
# Usage
settings = Settings()
db_url = settings.database_url  # Type: str (guaranteed)
```

### Pattern 2: Async Context Manager
```python
# Why this pattern?
# - Ensures proper cleanup
# - Handles errors gracefully
# - Resource management

class Database:
    async def __aenter__(self):
        self.conn = await connect()
        return self.conn
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.conn.close()
        
# Usage
async with Database() as conn:
    await conn.execute("SELECT...")
# Automatically closed
```

### Pattern 3: Repository Pattern
```python
# Why this pattern?
# - Abstracts data storage
# - Easy to test with mocks
# - Change DB without changing logic

class VMRepository:
    def __init__(self, db_pool):
        self.db_pool = db_pool
        
    async def get_running_vms(self):
        query = "SELECT * FROM vms WHERE status = 'running'"
        return await self.db_pool.fetch(query)
        
# Usage in service
vms = await vm_repo.get_running_vms()
```

### Pattern 4: Dependency Injection
```python
# Why this pattern?
# - Loose coupling
# - Easy testing
# - Clear dependencies

from fastapi import Depends

# Define dependency
async def get_db():
    async with Database() as db:
        yield db
        
# Use in endpoints
@app.get("/vms")
async def list_vms(db = Depends(get_db)):
    return await db.fetch_all("SELECT...")
```

### Pattern 5: DTO Pattern (Data Transfer Object)
```python
# Why this pattern?
# - Control what data is exposed
# - Version API responses
# - Add/remove fields safely

class VMResponse(BaseModel):
    id: str
    name: str
    status: str
    # Only expose needed fields
    
    class Config:
        from_attributes = True  # Convert from DB model
        
# Usage
return VMResponse.from_orm(db_vm)
```

---

# 8. Best Practices & Patterns

## Python Best Practices

### Code Organization
```
src/
├── config/          # Configuration
├── core/            # Core business logic
├── collectors/      # Infrastructure collectors
├── storage/         # Database layer
├── api/             # API endpoints
├── models/          # Data models
└── utils/           # Utilities
```

### Naming Conventions
```
✅ Good:
- get_vm_by_id()
- VMRepository
- COLLECTION_INTERVAL

❌ Bad:
- get()
- VMRepo
- interval
```

### Error Handling
```python
# Always handle specific exceptions
try:
    await collector.connect()
except ConnectionError as e:
    logger.error(f"Failed to connect: {e}")
    await self._reconnect()
except TimeoutError as e:
    logger.warning(f"Timeout: {e}")
    await asyncio.sleep(5)
except Exception as e:
    logger.critical(f"Unexpected: {e}")
    raise  # Let service handle
```

### Logging Strategy
```python
from loguru import logger

# Different levels for different purposes
logger.debug("Connecting to Proxmox...")  # Development
logger.info(f"Collected {len(vms)} VMs")   # Operations
logger.warning("High CPU detected")        # Attention needed
logger.error("Failed to collect metrics")  # Error, but continuing
logger.critical("Database connection lost") # Service impact
```

## Database Best Practices

### Indexing Strategy
```python
# Always index foreign keys and search fields
class Metric(Base):
    __tablename__ = 'metrics'
    __table_args__ = (
        Index('ix_metrics_vm_id_timestamp', 'vm_id', 'timestamp'),
        Index('ix_metrics_timestamp', 'timestamp'),
    )
```

### Query Optimization
```python
# Bad: N+1 queries
for vm in vms:
    metrics = await get_metrics(vm.id)  # One query per VM

# Good: Single query
metrics = await get_metrics_for_vms([vm.id for vm in vms])
```

## API Best Practices

### Versioning
```python
# Include version in URL
@app.get("/api/v1/vms")
async def list_vms_v1():
    # Version 1 implementation
    pass

@app.get("/api/v2/vms")
async def list_vms_v2():
    # Version 2 with improvements
    pass
```

### Pagination
```python
@app.get("/api/v1/vms")
async def list_vms(
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0)
):
    query = "SELECT * FROM vms LIMIT $1 OFFSET $2"
    return await db.fetch(query, limit, offset)
```

---

# 9. Testing Strategy

## Unit Testing

### Test Configuration
```python
# tests/conftest.py
import pytest
from config import Settings

@pytest.fixture
def test_settings():
    return Settings(
        database_url="sqlite:///:memory:",
        testing=True
    )
```

### Test Collector
```python
# tests/test_proxmox_collector.py
import pytest
from unittest.mock import Mock, patch

@pytest.mark.asyncio
async def test_collect_vms():
    # Mock Proxmox API
    mock_api = Mock()
    mock_api.nodes.get.return_value = [{'node': 'pve1'}]
    
    collector = ProxmoxCollector("host", "user", "pass")
    collector.proxmox = mock_api
    
    vms = await collector.collect_vms()
    assert len(vms) > 0
    mock_api.nodes.get.assert_called_once()
```

## Integration Testing

### Test Database
```python
# tests/test_database.py
@pytest.mark.asyncio
async def test_store_and_retrieve_vm():
    # Setup
    await init_db()
    
    # Store
    vm = create_test_vm()
    await store_vm(vm)
    
    # Retrieve
    result = await get_vm(vm['id'])
    assert result['name'] == vm['name']
```

## End-to-End Testing

### Test API
```python
# tests/test_api.py
from fastapi.testclient import TestClient
from api.main import app

def test_list_vms():
    client = TestClient(app)
    response = client.get("/api/v1/vms")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
```

---

# 10. Deployment & Operations

## Development Workflow

```
1. Clone repository
2. Create virtual environment
3. Install dependencies
4. Copy .env.example to .env
5. Update .env with credentials
6. Run docker-compose up
7. Access dashboard at http://localhost:8080
```

## Production Deployment

### Requirements
```
□ SSL/TLS certificates
□ Load balancer (nginx/haproxy)
□ Database backups
□ Monitoring (Prometheus/Grafana)
□ Log aggregation (ELK stack)
□ Alerting (PagerDuty/Slack)
```

### Deployment Steps
```bash
# 1. Build images
docker build -t infra-collector -f Dockerfile.collector .
docker build -t infra-api -f Dockerfile.api .

# 2. Push to registry
docker tag infra-collector registry.example.com/infra-collector:latest
docker push registry.example.com/infra-collector:latest

# 3. Deploy to production
docker-compose -f docker-compose.prod.yml up -d
```

## Monitoring & Alerting

### Key Metrics to Monitor
```
□ Collector health (up/down)
□ Collection lag (seconds)
□ API response time (ms)
□ Database connections
□ Redis memory usage
□ Number of VMs collected
□ Error rates
```

### Alert Rules
```yaml
# alerts.yml
- name: Collector Down
  condition: collector_status == 0
  severity: critical
  action: notify_team
  
- name: High API Latency
  condition: api_latency > 500
  severity: warning
  action: investigate
```

## Backup Strategy

### What to Backup
```
□ PostgreSQL database (daily)
□ Configuration files
□ .env file (secrets)
□ Collector logs
```

### Backup Commands
```bash
# Database backup
pg_dump -U infra infra_manager > backup_$(date +%Y%m%d).sql

# Restore
psql -U infra infra_manager < backup_20240115.sql
```

## Troubleshooting Guide

### Common Issues

**Issue: Collector won't connect to Proxmox**
```
Check:
1. Proxmox host is reachable (ping)
2. Credentials in .env are correct
3. API port (8006) is open
4. SSL verification setting
```

**Issue: Database connection errors**
```
Check:
1. PostgreSQL container is running
2. Database user/password correct
3. Network connectivity between containers
4. Connection pool size
```

**Issue: Dashboard shows no data**
```
Check:
1. Collector is running (docker logs)
2. API is accessible (curl localhost:8000/health)
3. Database has data (SELECT COUNT(*) FROM vms;)
4. Browser console for errors
```

---

# Appendices

## Appendix A: Glossary

| Term | Definition |
|------|------------|
| **VM** | Virtual Machine |
| **Hypervisor** | Software that creates and runs VMs |
| **Proxmox VE** | Open-source virtualization platform |
| **AIOps** | Artificial Intelligence for IT Operations |
| **IaC** | Infrastructure as Code |
| **ORM** | Object-Relational Mapping |
| **REST** | Representational State Transfer |
| **DTO** | Data Transfer Object |
| **DR** | Disaster Recovery |
| **SRE** | Site Reliability Engineering |

## Appendix B: Useful Commands

```bash
# Docker
docker-compose up -d           # Start services
docker-compose down             # Stop services
docker-compose logs -f          # View logs
docker-compose exec api bash    # Shell into container

# Database
docker-compose exec postgres psql -U infra  # Connect to DB

# API
curl http://localhost:8000/health           # Health check
curl http://localhost:8000/api/v1/vms       # List VMs

# Python
pytest tests/                   # Run tests
python -m core.collector_service # Run collector manually
```

## Appendix C: Resources & References

### Documentation
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Proxmox API Documentation](https://pve.proxmox.com/wiki/Proxmox_VE_API)
- [Docker Documentation](https://docs.docker.com/)

### Books
- "Clean Code" by Robert C. Martin
- "Design Patterns" by Gang of Four
- "Python Cookbook" by David Beazley
- "Database Design for Mere Mortals" by Michael Hernandez

### Online Courses
- Python Async Programming (Real Python)
- FastAPI Master Class (Udemy)
- Docker Mastery (Udemy)
- System Design Interview (YouTube)

---

# Getting Started Checklist

## Week 1: Setup & Planning
```
□ Set up development environment
□ Clone repository
□ Read through this guide
□ Set up Docker Desktop
□ Run the system locally
□ Explore the dashboard
```

## Week 2: Database & Models
```
□ Study SQLAlchemy models
□ Create first migration
□ Write database queries
□ Add a new field to VM model
□ Create a database index
```

## Week 3: Collectors
```
□ Understand Proxmox API
□ Modify collector to get new data
□ Add error handling
□ Write tests for collector
□ Add logging statements
```

## Week 4: API Development
```
□ Create new API endpoint
□ Add request validation
□ Implement pagination
□ Write API tests
□ Document endpoint in OpenAPI
```

## Week 5: Frontend
```
□ Modify dashboard layout
□ Add new chart type
□ Implement data filtering
□ Add loading states
□ Handle API errors gracefully
```

## Week 6: Integration
```
□ Connect all components
□ Test end-to-end flow
□ Performance testing
□ Security review
□ Documentation update
```

---

# Conclusion

This application is more than just code—it's a learning journey through modern software development practices. Each component teaches valuable skills:

- **Configuration**: Environment management, security
- **Database**: Data modeling, optimization
- **Collectors**: API integration, async programming
- **Services**: Background processing, error handling
- **API**: REST design, documentation
- **Dashboard**: Frontend development, visualization
- **Docker**: Containerization, orchestration

## What You'll Learn
- Modern Python development
- Async programming patterns
- Database design and optimization
- REST API development
- Frontend visualization
- Containerization with Docker
- System architecture
- Testing and deployment
- Monitoring and operations
- Team collaboration with Git

## Next Steps
1. Start with Phase 1: The Observer
2. Master each component before moving on
3. Contribute to code reviews
4. Document your learnings
5. Share knowledge with teammates
6. Gradually move to Phase 2

Remember: The goal is not just to build the app, but to understand why we build it this way. Every pattern, every technology choice has a reason. Question everything, learn continuously, and enjoy the journey!

---

**Happy Building! 🚀**

*AI Infrastructure Manager Team*
```

This comprehensive guide covers:

1. **System Architecture**: Visual diagrams and component interactions
2. **Component Deep Dives**: Each major component explained with code examples
3. **Learning Path**: Week-by-week topics organized by phase
4. **Best Practices**: Coding standards, patterns, and conventions
5. **Testing Strategy**: Unit, integration, and E2E testing approaches
6. **Deployment Guide**: Production considerations and operations
7. **Appendices**: Glossary, commands, and resources
8. **Getting Started Checklist**: Concrete first steps for each team member