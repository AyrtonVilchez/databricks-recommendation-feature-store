# Databricks Recommendation Feature Store Platform

An end-to-end Data Engineering platform for Machine Learning recommendation systems, built with Databricks, PySpark, Delta Lake, Unity Catalog, MLflow, and Lakebase.

## Project Overview

This project aims to design and implement a scalable Feature Store platform for an e-commerce recommendation system.

The platform will transform user interactions, product information, browsing activity, and purchase history into reusable features for Machine Learning models.

## Business Use Case

ShopSmart is a fictional e-commerce platform that wants to improve its personalized product recommendations.

The platform will leverage historical and real-time user behavior to generate features that help recommendation models identify customer preferences and product relevance.

## Architecture

The solution will include:

- Batch and streaming data ingestion.
- Medallion architecture (Bronze, Silver, Gold).
- Feature Engineering with PySpark.
- Offline Feature Store using Delta Lake.
- Online Feature Store using Lakebase.
- Point-in-time correct training datasets.
- MLflow experiment and model management.
- Model Serving and online inference.
- Data quality and feature monitoring.

## Technology Stack

| Technology | Purpose |
|---|---|
| Databricks | Data Engineering platform |
| PySpark | Distributed data processing |
| Delta Lake | Reliable data storage |
| Unity Catalog | Data and feature governance |
| MLflow | ML experiment and model management |
| Lakebase | Online feature serving |
| Python | Data generation and application logic |
| GitHub | Version control and documentation |

## Project Structure

The repository separates data generation, ingestion, transformations, feature engineering, serving, testing, and documentation.

## Development Roadmap

The project will be implemented through a structured 40-day development plan, with validated deliverables and GitHub commits throughout the development process.

## Status

Day 1 — Architecture and repository initialization in progress.