# Architecture Decision Records

> Source: [https://learn.microsoft.com/en-us/power-platform/alm/pipelines](https://learn.microsoft.com/en-us/power-platform/alm/pipelines)  
> Generated: March 05, 2026

---

## Summary Table

| ID | Decision Area | Status |
|----|---------------|--------|
| ADR-PPL-001 | Deployment Model | Accepted |
| ADR-PPL-002 | Environment Strategy | Accepted |
| ADR-PPL-003 | Governance | Accepted |
| ADR-PPL-004 | Ci Cd Integration | Accepted |
| ADR-PPL-005 | Identity And Security | Accepted |
| ADR-PPL-006 | Rollback Strategy | Accepted |
| ADR-PPL-007 | Compliance | Accepted |

---

### ADR-PPL-001 — Deployment Model
**Context:** The organization needs a standardized, supported, and low-friction approach to deploying Power Platform solutions across environments. Choosing the native deployment mechanism reduces complexity while aligning with Microsoft-supported ALM practices.  
**Decision:** Adopt first-party Power Platform Pipelines as the primary solution deployment mechanism within the Power Platform service.  
**Status:** Accepted  
**Best Practices:**
- Use Power Platform Pipelines for all solution deployments to nondevelopment environments.
- Deploy only managed solutions to QA, UAT, and production environments.
- Configure pipelines early in the project lifecycle to enforce consistent ALM practices.
- Avoid parallel custom deployment mechanisms that duplicate pipeline functionality.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-002 — Environment Strategy
**Context:** A clear separation of environments is required to ensure reliable deployments, traceability, and governance across the application lifecycle. The pipelines host plays a central orchestration role and must be isolated from active development.  
**Decision:** Use a dedicated production environment as the pipelines host with separate development and target environments linked per pipeline.  
**Status:** Accepted  
**Best Practices:**
- Provision a dedicated production environment to act as the pipelines host.
- Never use the pipelines host as a development environment.
- Clearly label and document each environment’s role (development, QA, production).
- Link environments to pipelines using the correct environment type during configuration.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-003 — Governance
**Context:** Uncontrolled deployments increase operational risk and can bypass quality and compliance checks. Central governance ensures deployments follow approved paths and cannot be altered midstream.  
**Decision:** Centrally govern deployments with admin-configured pipelines that enforce stage sequencing, approvals, and non-tamperable artifacts.  
**Status:** Accepted  
**Best Practices:**
- Require admins to configure all pipelines and deployment stages.
- Enforce sequential stage progression without allowing stage bypass.
- Enable approval-based delegated deployments for production stages.
- Regularly review pipeline audit logs and deployment history for compliance.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-004 — Ci Cd Integration
**Context:** Teams need CI/CD automation while keeping maker experiences simple and maintainable. Built-in pipelines provide core capabilities while allowing extension for advanced scenarios.  
**Decision:** Leverage built-in pipelines for core CI/CD while optionally extending them via Power Platform CLI, Azure DevOps, or GitHub.  
**Status:** Accepted  
**Best Practices:**
- Use built-in pipelines for standard solution deployment workflows.
- Extend pipelines only when advanced automation or integration is required.
- Use the Power Platform CLI for scripted and repeatable deployments.
- Integrate external CI/CD tools in a way that preserves pipeline governance controls.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-005 — Identity And Security
**Context:** Deployments must be attributable to a clear identity to support auditing, accountability, and security. Different scenarios require either human or noninteractive identities.  
**Decision:** Support maker-based deployments or delegated deployments using service principals with ownership assigned to the deploying identity.  
**Status:** Accepted  
**Best Practices:**
- Use maker-based deployments for lower environments and rapid iteration.
- Use delegated deployments with service principals for production releases.
- Grant the minimum required permissions to service principals.
- Document ownership and responsibility for each deployment identity.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-006 — Rollback Strategy
**Context:** Deployment failures or regressions require a reliable and auditable rollback mechanism. Stored pipeline artifacts enable controlled redeployment without rebuilding solutions.  
**Decision:** Enable pipeline rollback to redeploy previously exported solution versions from pipeline run history when required.  
**Status:** Accepted  
**Best Practices:**
- Enable pipeline settings that allow redeployment of previous versions.
- Use rollback only for verified and tested solution artifacts.
- Document rollback procedures and approval requirements.
- Regularly validate that historical artifacts are retained and accessible.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-007 — Compliance
**Context:** Regulatory, audit, and licensing requirements demand stronger controls over environments used in deployments. Managed Environments provide built-in compliance and monitoring capabilities.  
**Decision:** Require pipeline target environments to be Managed Environments to meet compliance, audit, and licensing requirements.  
**Status:** Accepted  
**Best Practices:**
- Enable Managed Environments for all pipeline target environments.
- Configure automatic conversion of pipeline targets to Managed Environments.
- Verify licensing requirements for all Managed Environments.
- Periodically audit environment settings to ensure compliance remains enforced.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---
