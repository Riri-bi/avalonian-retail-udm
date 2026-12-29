# Avalonian Retail Unified Data Model (UDM)

Data Engineering | Data Integration | Data Architecture

**Developer:** Ria Orolfo Vergara  
**Organization:** Avalonian Solutions  
**Status:** In Progress — Phase 1: Data and Infrastructure Foundation

## Project Background

This project is a personal passion project and a long-term professional aspiration of mine.

Throughout my career in business intelligence, I have encountered challenges involving fragmented data sources, inconsistent business definitions, manual reconciliation, and disconnected reporting solutions. These experiences inspired me to explore how organizations can establish a unified, reliable, and maintainable data foundation.

Building an end-to-end Unified Data Model has been a dream project of mine. It gives me the opportunity to bring together my professional experience while challenging myself to learn technologies and engineering practices beyond my existing expertise.

I recognize that there is still much for me to learn, particularly in infrastructure management, pipeline orchestration, and AI-assisted data engineering. Rather than presenting a finished solution, I want this repository to document my genuine learning journey, including technical decisions, mistakes, challenges, and improvements.

The project uses Meridian Retail, a fictional retail enterprise with multiple independent business systems. All datasets are synthetic, and no confidential or actual client data is used.

## Business Problem

Meridian Retail operates across five independent
business systems:

- Point of Sale (POS)
- E-Commerce
- Customer Relationship Management (CRM)
- Inventory Management
- Marketing

Each system maintains its own data structures,
identifiers, and reporting definitions.

The objective is to integrate these data sources
into a unified analytical model that supports
consistent reporting across business functions.

## Current Implementation

The initial development phase focuses on preparing
the infrastructure, source data, and validation
processes required for subsequent integration.

Implemented components include:

- Dedicated Ubuntu-based development environment
- LVM-based storage allocation
- Remote development using VS Code and SSH
- Docker Engine configuration
- PostgreSQL Docker Compose configuration
- Python-based synthetic data generation
- Python-based source data validation
- Initial JSON source-system data contracts
- Initial SQL database schemas
- Git-based version control

Database deployment, ingestion pipelines, data
transformation, and unified modeling are the next
implementation stages.

## Target Architecture

```mermaid
flowchart TD
    A[POS] --> F[Synthetic Source Data]
    B[E-Commerce] --> F
    C[CRM] --> F
    D[Inventory] --> F
    E[Marketing] --> F

    F --> G[Python Data Validation]

    G -. Planned .-> H[Bronze - Raw Data]
    H -.-> I[Silver - Standardized Data]
    I -.-> J[Gold - Unified Data Model]

    K[AI-Assisted Schema Mapping] -. Planned .-> I

    J -.-> L[Power BI]
    J -.-> M[Advanced Analytics]
```

Solid connections represent the initial source data
generation and validation process.

Dashed connections represent planned implementation.

## Technology Stack

| Technology | Purpose | Status |
|---|---|---|
| Ubuntu | Development server | Configured |
| Linux LVM | Storage allocation | Configured |
| Docker | Containerized infrastructure | Configured |
| Python | Data generation and validation | Implemented scripts |
| SQL | Database schema development | Initial schemas |
| PostgreSQL | Database and analytical storage | Deployment planned |
| dbt | Data transformation | Planned |
| Power BI | Analytical reporting | Planned |
| AI / LLM | Schema mapping assistance | Planned |
| Git | Version control | Implemented |

## Source System Simulation

The source systems are represented using different
data formats to simulate heterogeneous enterprise
data exports.

| Business System | Source Format |
|---|---|
| POS | CSV |
| E-Commerce | JSONL |
| CRM | CSV |
| Inventory | CSV and XLSX |
| Marketing | JSONL |

Live source database connections and REST API
integrations are planned for future implementation.

## Synthetic Data Generation

A Python script generates configurable and
reproducible datasets using a configurable random seed.

The default generation configuration is:

| Dataset | Expected Records |
|---|---:|
| Customers | 1,000 |
| Products | 100 |
| POS sales lines | 5,000 |
| E-commerce order lines | 3,000 |
| Inventory snapshots | 9,000 |
| Marketing activity records | 1,800 |

The generator deliberately uses different product
and customer identifiers across simulated source
systems to represent common integration challenges.

For example, the same product may have different
identifiers in POS, inventory, and e-commerce.

Customer identifier relationships are explicitly
defined in the synthetic data assumptions.
They are not inferred by AI in the current phase.

[View synthetic data generator](src/generate_data.py)

## Data Quality Validation

Before implementing ingestion, I prepared a basic
validation script to check the generated source data.

Current validation checks include:

- Expected source record counts
- Customer ID uniqueness
- Product ID uniqueness
- POS transaction-line uniqueness
- E-commerce order-line uniqueness
- Marketing activity uniqueness
- Product references across source datasets
- POS customer references
- E-commerce customer identifier format

The validation script compares generated records
against a dataset manifest.

[View validation script](src/validate_data.py)

## Initial Database Schemas

Initial SQL schemas have been created for:

- CRM
- POS
- Analytical warehouse

[View database schemas](schemas/)

These schemas provide a starting point for database
deployment and future transformation development.

## Technical Decisions

| Decision | Reason |
|---|---|
| Local-first infrastructure | Control development costs and maintain flexibility |
| Docker | Support isolated and reproducible service configurations |
| PostgreSQL | Use an accessible relational database for development |
| Multiple source formats | Simulate integration across heterogeneous systems |
| Seeded synthetic data | Support reproducible development and validation |
| Medallion architecture | Separate raw, standardized, and analytical data |
| dbt | Plan modular and maintainable SQL transformations |

These decisions will be reviewed as the technical
and business requirements evolve.

## Planned AI-Assisted Schema Mapping

AI will be introduced after the initial integration
and transformation workflow has been established.

The intended use of AI is to assist with:

- Source-schema interpretation
- Identification of semantic similarities
- Suggested column mappings
- Suggested transformation rules
- Identification of potential data inconsistencies

AI-generated recommendations will require human
review and validation before implementation.

The objective is not to replace engineering judgment,
but to reduce repetitive mapping activities while
maintaining data quality and accountability.

## Running the Current Implementation

### Prerequisites

- Python 3
- Git
- Docker and Docker Compose (optional for Phase 1)

### Linux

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

Generated datasets are excluded from version control
and can be recreated using the Python generator.

## Repository Structure

```text
avalonian-retail-udm/
├── ai_mapping/       # Planned AI-assisted mapping
├── config/           # Source data contracts
├── dashboards/       # Planned reporting
├── dbt/              # Planned transformations
├── docs/             # Documentation
├── ingestion/        # Planned ingestion pipelines
├── schemas/          # Initial SQL schemas
├── src/
│   ├── generate_data.py
│   └── validate_data.py
├── tests/            # Planned automated tests
├── .env.example
├── .gitignore
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Current Limitations and Next Steps

The current phase establishes the foundation
for integrating multiple retail data sources.

Development priorities:

- [x] Configure development infrastructure
- [x] Prepare synthetic source datasets
- [x] Develop initial data validation scripts
- [x] Define initial source data contracts
- [x] Prepare initial database schemas
- [x] Validate Docker Compose configuration
- [ ] Deploy PostgreSQL databases
- [ ] Implement source ingestion pipelines
- [ ] Establish Bronze data layer
- [ ] Implement dbt transformations
- [ ] Standardize cross-system identifiers
- [ ] Develop the Unified Data Model
- [ ] Implement analytical reporting
- [ ] Integrate AI-assisted schema mapping
- [ ] Establish monitoring and automated testing

## Development Principles

This project follows Avalonian Solutions' approach
to technology implementation:

- Start with the business problem.
- Select technologies appropriate to the requirements
  and available budget.
- Prioritize maintainability and data quality.
- Validate functionality before expanding scope.
- Document technical decisions and limitations.

## About the Developer

I am Ria Orolfo Vergara, a Business Intelligence
and Data Engineering professional with seven years
of industry experience.

My background includes enterprise reporting, data
warehouse modernization, ETL/ELT development,
dimensional modeling, report migration, and
technical leadership.

This independent project applies my professional
experience to the incremental development of a
multi-source retail data platform.