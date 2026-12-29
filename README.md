
# Avalonian Solutions — AI-Assisted Retail Unified Data Model

**End-to-End Data Engineering & AI Portfolio**

**Project Status:** Active Development | Phase 1

## Project Overview

This project demonstrates the design and incremental
implementation of a scalable, cost-conscious data
engineering platform that integrates heterogeneous
retail data sources into a governed Unified Data Model
(UDM).

The case study uses Meridian Retail, a fictional retail
enterprise, to simulate real-world challenges involving
fragmented business systems, inconsistent data structures,
data quality, and cross-functional reporting.

All records are synthetic. No actual client data or
personal information is used.

## Infrastructure Milestones

- Configured a dedicated Ubuntu-based analytics environment.
- Implemented LVM-based storage allocation for databases,
  data lake, Docker, analytics, and backups.
- Established remote development using VS Code and SSH.
- Configured Docker Engine and containerd to use dedicated
  storage.
- Validated container runtime functionality.
- Migrated the existing project from NAS to Ubuntu.
- Established Git-based version control.
- Validated PostgreSQL Docker Compose configuration.

## Technology Stack

| Technology | Purpose | Status |
|---|---|---|
| Ubuntu | Analytics server | Configured |
| Linux LVM | Storage management | Configured |
| Docker | Containerized infrastructure | Validated |
| Git / GitHub | Version control | In progress |
| Python | Synthetic data and validation | Scripts created |
| SQL | Database schema development | Initial schemas created |
| PostgreSQL | Data warehouse | Deployment planned |
| dbt | Data transformation | Planned |
| Power BI | Business intelligence | Planned |
| AI / LLM | Intelligent schema mapping | Planned |

## Target Architecture

```mermaid
flowchart TD
    A[POS System] --> F[Data Ingestion]
    B[E-Commerce] --> F
    C[CRM System] --> F
    D[Inventory] --> F
    E[Marketing] --> F
    F --> G[Bronze - Raw Data]
    G --> H[Silver - Standardized Data]
    H --> I[Gold - Unified Data Model]
    J[AI-Assisted Schema Mapping] -.-> H
    I --> K[Power BI]
    I --> L[Advanced Analytics]
```

The architecture above represents the target design.
Components are being implemented incrementally.

## Development Principles

- Business-driven technology decisions
- Cost-conscious infrastructure
- Data quality and governance
- Security by design
- Reproducible and maintainable solutions
- Transparent documentation

---

## Source System Integration

The project simulates five independent business systems
with heterogeneous data structures and formats.

| Business System | Simulated Technology | Data Format |
|---|---|---|
| Point of Sale (POS) | PostgreSQL | CSV |
| E-Commerce | REST API | JSONL |
| Customer Relationship Management | SQL Server | CSV |
| Inventory Management | Excel | XLSX / CSV |
| Marketing | REST API | JSONL |

Phase 1 simulates source-system exports. Live database
connections and REST API endpoints will be implemented
in subsequent phases.

## Current Technical Deliverables

- Python-based synthetic data generation.
- Python-based data validation scripts.
- Source-system data contracts defined in JSON.
- Initial SQL schemas for CRM, POS, and the data warehouse.
- PostgreSQL container configuration using Docker Compose.
- Environment variable configuration template.
- Dedicated Linux-based development environment.
- Git-based source code management.

## Repository Structure

```text
avalonian-retail-udm/
├── ai_mapping/          # Planned AI-assisted schema mapping
├── config/              # Source-system data contracts
├── dashboards/          # Planned BI dashboards
├── data/                # Locally generated synthetic data
├── dbt/                 # Planned transformation models
├── docs/                # Technical documentation
├── ingestion/           # Planned ingestion pipelines
├── schemas/
│   ├── crm.sql
│   ├── pos.sql
│   └── warehouse.sql
├── src/
│   ├── generate_data.py
│   └── validate_data.py
├── tests/               # Planned automated tests
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md
```

Generated datasets are excluded from version control
and can be recreated using the Python scripts.

## Getting Started

### Prerequisites

- Python 3
- Git
- Docker and Docker Compose (optional for Phase 1)

### Linux / Ubuntu

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/generate_data.py
python src/validate_data.py
```

### Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src/generate_data.py
python src/validate_data.py
```

### Validate Docker Compose Configuration

```bash
docker compose --env-file .env.example config --quiet
```

Database deployment is planned for the next implementation
stage. Example credentials must be replaced with secure
local credentials before deployment.

## Implementation Roadmap

- [x] Analytics server and storage configuration
- [x] Remote development environment
- [x] Docker runtime configuration and validation
- [x] Initial project structure
- [x] Synthetic data generation scripts
- [x] Initial source-system contracts
- [x] Initial SQL schemas
- [x] Docker Compose configuration validation
- [ ] Source database deployment
- [ ] Multi-source ingestion pipelines
- [ ] Data quality and reconciliation framework
- [ ] Bronze, Silver, and Gold data layers
- [ ] dbt transformation models
- [ ] Unified dimensional data model
- [ ] Power BI semantic models and dashboards
- [ ] Pipeline orchestration and monitoring
- [ ] Performance optimization
- [ ] AI-assisted schema mapping
- [ ] Advanced analytics and machine learning

## Planned AI Integration

AI will be introduced as an assistive component rather
than an autonomous replacement for data engineering.

Planned capabilities include:

- Source-schema analysis and metadata interpretation.
- Semantic matching across heterogeneous data sources.
- Suggested field mappings and transformation rules.
- Identification of potential data quality issues.
- Human-reviewed mapping recommendations.

All AI-generated recommendations will be subject to
validation, governance, and human approval.

## Data Governance and Security

- Synthetic datasets only.
- Environment-based credential management.
- Separation of infrastructure, data, and source code.
- Generated datasets excluded from version control.
- Human oversight of AI-assisted transformations.
- Reproducible and documented engineering processes.

---

*This repository is an actively developing portfolio
project. Documentation and implementation will evolve
as additional milestones are completed.*
