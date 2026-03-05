# Product Requirements Documents

> Source: [https://learn.microsoft.com/en-us/power-platform/alm/pipelines](https://learn.microsoft.com/en-us/power-platform/alm/pipelines)  
> Generated: March 05, 2026

---

## Summary Table

| # | Title | Goals | Personas |
|---|-------|-------|----------|
| 1 | Power Platform Deployment Pipelines | Democratize ALM and CI/CD for Power Platform and Dynamics 365; Reduce time, effort, and expertise required for solution deployments | Power Platform administrators, Citizen developers (makers) |

---

## Power Platform Deployment Pipelines

**Background:** Power Platform pipelines provide a built-in, governed CI/CD and ALM experience that reduces the complexity of deploying solutions across environments. They are designed to democratize ALM by making automated deployments accessible to admins, makers, and professional developers without requiring deep DevOps expertise.

**Goals:**
- Democratize ALM and CI/CD for Power Platform and Dynamics 365
- Reduce time, effort, and expertise required for solution deployments
- Ensure governed, compliant, and auditable deployments
- Support scalability from citizen development to pro-dev scenarios

**Target Audience:**
- Power Platform administrators
- Citizen developers (makers)
- Professional developers
- Enterprise IT and governance teams

**Functional Requirements:**
- Allow admins to centrally configure and govern deployment pipelines
- Enable makers to deploy solutions from development environments with minimal clicks
- Prevalidate deployments for dependencies, connections, and environment variables
- Automatically export and store solution artifacts for each deployment
- Enforce sequential pipeline stages and prevent bypassing governance controls
- Support approvals, delegated deployments, and service principal authentication
- Provide CLI access for listing and running pipelines
- Allow extensibility and integration with external CI/CD tools

**User Stories:**
- As an admin, I want to configure deployment pipelines centrally so that solution deployments are governed and compliant.
- As a maker, I want to deploy my solution with a few clicks so that I don't need to understand complex ALM processes.
- As a developer, I want to deploy solutions using a single CLI command so that I can automate and integrate deployments into CI/CD workflows.
- As a tenant admin, I want to enforce Managed Environments for pipeline targets so that governance standards are met automatically.

**Constraints:**
- Pipelines cannot deploy Dataverse data
- Cross-tenant deployments are not supported
- Only managed solutions can be deployed to nondevelopment environments
- Advanced solution import behaviors (update vs upgrade) are not configurable
- Multiple solutions cannot be deployed in a single pipeline run
- Pipelines require Managed Environments for all non-development targets

**Success Metrics:**
- Reduction in deployment time compared to manual processes
- Increased deployment success rate due to prevalidation
- Adoption rate of pipelines across environments and teams
- Decrease in deployment-related errors or rollbacks
- Compliance with Managed Environment and approval policies

**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---
