# Databricks Environment — ShopSmart

## 1. Environment Overview

| Property | Configuration |
|---|---|
| Cloud Provider | AWS |
| AWS Region | us-east-2 |
| Compute | Serverless |
| Data Governance | Unity Catalog |
| Environment | DEV |
| Databricks CLI | 1.30.0 |
| Authentication | OAuth |
| Deployment Management | Declarative Automation Bundles |

## 2. Unity Catalog

Main catalog:

`ml_feature_store`

The catalog uses Unity Catalog managed storage. No catalog-specific storage root or external storage location was configured.

Predictive Optimization is enabled through the metastore configuration.

### Schemas

| Schema | Responsibility |
|---|---|
| bronze | Raw ingested data |
| silver | Cleaned and standardized data |
| gold | Curated business data |
| features | Offline feature engineering |
| ml | Machine learning experiments and artifacts |
| monitoring | Data quality and ML monitoring |

## 3. Storage Architecture

Managed volume:

`ml_feature_store.bronze.raw_data`

Volume path:

`/Volumes/ml_feature_store/bronze/raw_data/`

Purpose:
- Store original source files.
- Support batch ingestion.
- Provide an organized landing area for ShopSmart datasets.

Delta tables will be managed separately within their corresponding Unity Catalog schemas.

## 4. Authentication

The local development environment uses Databricks CLI with OAuth authentication.

Configured CLI profile:

`RETAIL_DEV`

The profile points to the AWS workspace used by the ShopSmart project.

No credentials or tokens are stored in the Git repository.

## 5. Deployment Management

Declarative Automation Bundles are used to manage Databricks resources as code.

Bundle name:

`shopsmart_recommendation_feature_store`

Target:

`dev`

Deployment mode:

`development`

Configuration file:

`databricks.yml`

The Bundle validation completed successfully using:

`databricks bundle validate -t dev --profile RETAIL_DEV`

No resources have been deployed through the Bundle yet.

## 6. Local Development Configuration

Project configuration:

`config/dev.yml`

This file defines the environment, Databricks profile, AWS region, Unity Catalog schemas, storage volume and processing mode.

## 7. Infrastructure Status

| Component | Status |
|---|---|
| Databricks workspace | Verified |
| Unity Catalog catalog | Created |
| Six application schemas | Created |
| Managed volume | Created |
| OAuth authentication | Verified |
| Local environment configuration | Validated |
| Declarative Automation Bundle | Validated |
| Bundle deployment | Pending |

## 8. Architecture Decisions

- Use Serverless Compute as the primary processing environment, subject to feature compatibility.
- Use Unity Catalog as the central governance layer.
- Use managed storage initially.
- Keep raw files in a managed volume.
- Store curated datasets as Delta tables.
- Manage deployment configurations through Git.
- Keep DEV and PROD environments logically separated.
- Evaluate Lakebase availability and configuration before implementing online feature serving.