# Environment and Deployment Strategy

## 1. Objective

Define the environment separation, configuration management, Git workflow, and deployment strategy for the ShopSmart Recommendation Feature Store Platform.

The project uses Databricks Declarative Automation Bundles to prepare and manage deployments across development and production environments.

## 2. Environment Strategy

The project defines two logical environments:

| Configuration | DEV | PROD |
|---|---|---|
| Environment | `dev` | `prod` |
| Unity Catalog | `ml_feature_store` | `ml_feature_store_prod` |
| Compute | Serverless | Serverless |
| Processing mode | Development | Production |
| Bundle target | `dev` | `prod` |

Each environment has its own YAML configuration:

- `config/dev.yml`
- `config/prod.yml`

Both environments use the same logical schema structure:

- `bronze`
- `silver`
- `gold`
- `features`
- `ml`
- `monitoring`

## 3. Workspace and Infrastructure Strategy

### Current infrastructure

The project currently has one Databricks workspace hosted on AWS in the `us-east-2` region.

The development environment is provisioned in this workspace using the `ml_feature_store` Unity Catalog.

### Production preparation

The production target is configured as a deployment template using:

- Catalog: `ml_feature_store_prod`
- Bundle target: `prod`
- Deployment mode: `production`
- Workspace root path: restricted user workspace directory.

The production catalog has not been created, and no production resources have been deployed.

The current production target temporarily points to the existing development workspace. This is a configuration placeholder, not a separate production environment.

A dedicated production workspace is recommended before enabling real production deployments.

## 4. Databricks Bundles Configuration

The root `databricks.yml` file defines the project bundle and its deployment targets.

### DEV target

- Uses development deployment mode.
- Uses the `ml_feature_store` catalog.
- Deploys to a user-specific workspace directory.

### PROD target

- Uses production deployment mode.
- Uses the future `ml_feature_store_prod` catalog.
- Uses a restricted workspace root path instead of `/Workspace/Shared`.

Both targets have passed `databricks bundle validate`.

No bundle deployment has been executed as part of this configuration stage.

## 5. Git Branching Strategy

The repository uses two primary branches:

- `develop`: integration and ongoing development.
- `main`: stable and validated project state.

The intended workflow is:

1. Implement and test changes in `develop`.
2. Validate code, configuration, and infrastructure definitions.
3. Merge validated changes from `develop` into `main`.
4. Use `main` as the reference for stable releases.

Production deployment will require additional environment and identity configuration before activation.

## 6. Authentication and Identity

The current Databricks CLI profile is `RETAIL_DEV`, authenticated through OAuth.

This profile is used for development and temporarily referenced by the production configuration.

For a real production deployment, the project should use an appropriately configured service principal and production-specific permissions rather than relying on an individual developer's identity.

No credentials or secrets are stored in the repository.

## 7. Production Readiness Requirements

Before enabling production deployments, the following conditions must be addressed:

- Provision a dedicated production Databricks workspace.
- Configure production authentication and a service principal.
- Create the `ml_feature_store_prod` Unity Catalog.
- Configure production storage and access permissions.
- Validate deployment paths and environment-specific settings.
- Define the release and rollback process.
- Execute deployment validation and controlled production testing.

## 8. Current Status

| Component | Status |
|---|---|
| DEV environment | Configured |
| PROD configuration | Prepared |
| Unity Catalog DEV | Created |
| Unity Catalog PROD | Not created |
| DEV Bundle validation | Passed |
| PROD Bundle validation | Passed |
| Separate PROD workspace | Not available |
| Production deployment | Not executed |

**Conclusion:** The project has a validated DEV environment and a prepared PROD deployment configuration. Production activation remains pending dedicated infrastructure, identity, and access-control setup.