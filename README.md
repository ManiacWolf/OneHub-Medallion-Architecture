# OneHub Medallion Architecture

## Overview

OneHub Medallion Architecture is an enterprise-oriented data engineering project that implements a scalable Medallion Architecture using Azure Data Factory, Azure Data Lake Storage Gen2, Azure SQL Database, Databricks, PySpark, and Unity Catalog.

The project demonstrates end-to-end ingestion, validation, transformation, orchestration, SQL processing, business-level transformation, aggregation, and Gold-layer generation across heterogeneous data sources.

## Architecture

![Overall Architecture](Docs/Architecture/OneHub_Overall_Architecture.png)

## Technology Stack

- Azure Data Factory
- Azure Data Lake Storage Gen2
- Azure SQL Database
- Databricks Free Edition
- PySpark
- Python
- SQL
- Unity Catalog
- Git / GitHub

## Project Objectives

- Implement a complete Bronze-Silver-Gold data architecture.
- Build metadata-driven ingestion pipelines using Azure Data Factory.
- Process SAP-based CSV sources through ADLS Gen2.
- Process SQL-based source data through Source SQL and Target SQL.
- Perform transformation and business processing using Databricks and PySpark.
- Generate business-ready Gold-layer datasets.
- Demonstrate data quality, orchestration, optimization, and cloud data engineering practices.

## Data Sources

### SAP Sources

- MARA
- VBAP
- VBRK

### SQL Sources

- INVOICE_LINE_ITEM
- PRODUCING_STAT_RATIO_DETAIL
- COSTLIST

## Medallion Architecture

### Bronze Layer

Raw ingested data is stored in ADLS Gen2 Bronze storage with metadata and processing information.

### Silver Layer

Data is validated, cleaned, transformed, and prepared for downstream analytical processing.

### Gold Layer

Business-ready datasets are generated through transformations, joins, aggregations, and analytical processing.

## Azure Data Factory

Azure Data Factory is responsible for ingestion, orchestration, metadata-driven processing, SQL movement, and Gold-layer generation.

![ADF Architecture](Docs/Architecture/OneHub_ADF_Architecture.png)

### Major Pipelines

- PL_SAP_Bronze_Ingestion
- PL_Bronze_To_Silver
- PL_SourceSQL_To_TargetSQL
- PL_SQL_To_Gold
- PL_Master_Orchestration

## Databricks

Databricks is used for PySpark-based transformation and analytical processing.

![Databricks Architecture](Docs/Architecture/OneHub_Databricks_Architecture.png)

The Databricks implementation includes:

- Bronze data validation
- Silver transformation
- VBRK and VBAP processing
- Business-level joins
- Filtering and column selection
- Aggregation
- Gold-layer generation
- Unity Catalog integration
- Serverless-compatible Spark processing

## SQL Processing

The project processes SQL source data through Source SQL and Target SQL environments before generating downstream Gold-layer outputs.

## Data Flow

```text
SAP CSV Sources
      |
      v
Azure Data Factory
      |
      v
ADLS Bronze
      |
      v
ADLS Silver
      |
      v
Databricks
      |
      v
Business Transformations
      |
      v
Gold
      |
      +----------------+
      |                |
      v                v
   Gold ADLS       Gold Tables


SQL sources follow a parallel processing path through Source SQL, Target SQL, and Gold processing.

Key Features
Metadata-driven ETL
Medallion Architecture
Parameterized ingestion
Multi-source data processing
Data quality validation
Business transformations
Join and aggregation processing
Azure Data Factory orchestration
PySpark processing
Unity Catalog
Serverless Databricks compatibility
Git-based project versioning
Project Structure
OneHub Medallion Project/
│
├── ADF/
│   └── ARM/
│
├── Databricks/
│   ├── Notebooks/
│   ├── SQL/
│   └── Documentation/
│
├── SQL/
│
├── Docs/
│   ├── Architecture/
│   ├── Screenshots/
│   └── PPT/
│
└── README.md
Data Quality

The pipelines and Databricks processing include data validation and quality-related metadata to ensure that downstream processing operates on controlled datasets.

Performance Optimization

The Databricks implementation includes Spark execution-plan analysis and serverless-compatible optimization techniques.

Documentation

Detailed project documentation, architecture diagrams, screenshots, and presentation material are available under the Docs/ directory.

Future Enhancements
Production-grade secret management
CI/CD automation
Automated monitoring and alerting
Advanced incremental processing
Data lineage
Automated data-quality monitoring
Production-scale compute configuration


Author
Ankur Bansal
Data Engineer