# Power Platform Pipelines — ADR & Best Practices

## Decision Summary

| ID | Decision Area | Status | Source |
|----|--------------|--------|--------|
| ADR-PPL-001 | Deployment Model | Accepted | [pipelines](https://learn.microsoft.com/en-us/power-platform/alm/pipelines) |
| ADR-PPL-002 | Governance & Approvals | Accepted | [pipelines](https://learn.microsoft.com/en-us/power-platform/alm/pipelines) |
| ADR-PPL-003 | CI/CD Integration | Accepted | [extend-pipelines](https://learn.microsoft.com/en-us/power-platform/alm/extend-pipelines) |
| ADR-PPL-004 | Pre-Deployment Validation | Accepted | [pipelines](https://learn.microsoft.com/en-us/power-platform/alm/pipelines) |
| ADR-PPL-005 | Safe & Immutable Deployments | Accepted | [pipelines](https://learn.microsoft.com/en-us/power-platform/alm/pipelines) |
| ADR-PPL-006 | Environment Strategy | Accepted | [pipelines](https://learn.microsoft.com/en-us/power-platform/alm/pipelines) |
| ADR-PPL-007 | Identity & Service Principals | Accepted | [delegated-deployments-setup](https://learn.microsoft.com/en-us/power-platform/alm/delegated-deployments-setup) |

---

## ADR Details

### ADR-PPL-001 — Deployment Model
**Context:** Power Platform Pipelines embed CI/CD automation directly into the service so that admins, makers, and developers can deploy solutions through sequential governed stages (Dev → QA → Production) without deep ALM expertise. Pipelines deploy solutions plus target-environment configuration (connections, connection references, and environment variables).
**Decision:** Adopt Power Platform Pipelines as the standard deployment mechanism for all Power Platform solutions, replacing manual export/import workflows.
**Status:** Accepted
**Best Practices:**
- Configure a dedicated **pipelines host** environment (production-grade, not a dev or default environment) to centralize orchestration and audit logs.
- Model pipeline stages explicitly (Development → QA → Production) and enforce sequential promotion—no stage skipping is permitted by the platform.
- Store solution artifacts in the pipelines host and download unmanaged exports to source control as a secondary backup.
- Deploy only **managed solutions** to non-development environments to avoid unmanaged customization conflicts.
- Use `pac pipeline` CLI commands to trigger pipeline runs from external scripts and CI/CD tools.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-002 — Governance & Approvals
**Context:** Admins need centralized control over who can deploy what and to which environments, especially in enterprise scenarios with both citizen developers and professional developers. Pipelines support approval-based delegated deployments and automatic audit logging.
**Decision:** Enable delegated deployments with approval gates for all production-stage pipeline runs, and require Managed Environments for all non-development pipeline targets.
**Status:** Accepted
**Best Practices:**
- Enable **delegated deployments** so that a trusted service principal or admin approves production promotions rather than makers triggering them directly.
- Assign the **Deployment Pipeline Administrator** security role only to designated operators; do not grant it broadly.
- Enforce **Managed Environments** on all QA and Production environments; automate this via the pipeline host setting to remain compliant post-February 2026.
- Use out-of-the-box **Power BI reports** in the pipelines app for deployment analytics; build custom reports via the Reporting overview for organization-specific KPIs.
- Configure **bulk delete jobs** on the Dataverse pipelines host to enforce data retention policies and limit storage accumulation.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-003 — CI/CD Integration
**Context:** Power Platform Pipelines handle core deployment. Complex enterprise scenarios (multi-tenant, source control diffing, advanced test orchestration) may require integration with Azure DevOps or GitHub. Pipelines expose extensibility hooks and the `pac pipeline` CLI.
**Decision:** Use Power Platform Pipelines as the primary deployment engine and integrate with Azure DevOps or GitHub Actions only for scenarios not natively supported (cross-tenant, granular diffs, advanced test gates).
**Status:** Accepted
**Best Practices:**
- Call `pac pipeline deploy` from CI/CD pipelines (Azure DevOps / GitHub Actions) to trigger platform-managed deployments rather than reimplementing export/import logic.
- Use **pipelines extensibility** (Power Automate hooks) for pre/post-deployment custom logic such as notifications, custom validation, or ITSM ticket creation.
- For cross-geo deployments, enable the **Cross-Geo Solution Deployments** setting on the host; use separate hosts per geographic region when cross-geo must be prohibited.
- Pin each solution to a **single pipeline** to avoid run-history fragmentation across the Deployment Pipeline Configuration app.
- When using ALM Accelerator alongside pipelines, clearly delineate responsibilities: pipelines for in-product low-code deployments, ALM Accelerator for advanced pro-dev flows.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/extend-pipelines

---

### ADR-PPL-004 — Pre-Deployment Validation
**Context:** Makers may inadvertently deploy solutions with missing dependencies, broken connection references, or misconfigured environment variables. Pipelines perform pre-validation against the target environment before deployment begins, surfacing issues upfront.
**Decision:** Rely on pipeline-native pre-deployment validation as the first gate and supplement with Solution Checker for pro-code quality gates.
**Status:** Accepted
**Best Practices:**
- Treat pipeline pre-validation failures as **blocking errors**; do not work around them by patching the target environment post-deployment.
- Configure **connections and environment variables** upfront before first deployment; use admin-preconfigured connections where possible to reduce maker friction.
- Run **Solution Checker** as an automated step before solution submission to catch quality and performance rule violations early.
- Publish individual objects as they are saved during development; pipelines do not auto-publish unmanaged customizations before export.
- Validate solution health in a separate **Developer environment** before initiating the first full pipeline run to QA.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-005 — Safe & Immutable Deployments
**Context:** Pipelines export a solution artifact the moment the maker requests deployment and lock it from modification. The same artifact must traverse all stages in order. Rollback is available by redeploying a prior version from run history.
**Decision:** Treat all solution artifacts as immutable once submitted for deployment; enable rollback settings on all pipelines to allow redeployment of prior versions.
**Status:** Accepted
**Best Practices:**
- Enable the **redeploy previous solution versions** setting so rollback does not require manual artifact manipulation.
- Never attempt to increment the solution version inside the pipelines host artifact to bypass normal pipeline flow; use the documented manual import path only as a last resort.
- Apply the **same solution artifact** across all stages—do not re-export between QA and Production to prevent environment-specific drift.
- Retain **audit log access** in the pipelines host; customization exports are stored automatically and must remain accessible for compliance review.
- Configure **retention policies** via Dataverse bulk delete jobs on the host to manage artifact storage without removing artifacts still within active rollback windows.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-006 — Environment Strategy
**Context:** A well-defined environment topology is required: a pipelines host (production), one or more development environments, and target environments (QA, Production). Dev environments can be Developer-plan; all non-dev targets must be Managed Environments with premium licenses.
**Decision:** Define a minimum three-tier environment topology (Development → QA → Production) with a separate pipelines host, Managed Environments for targets, and no reuse of the host as a dev or target environment.
**Status:** Accepted
**Best Practices:**
- Use **Developer-plan environments** for development and QA to reduce license costs; ensure production targets have appropriate premium licensing.
- Never use the **default environment** as the pipelines host; it lacks the governance controls and isolation required for reliable orchestration.
- Link each environment to exactly **one host**; to move an environment to a different host, delete the old environment record before creating the new association.
- Do not use the host environment for active development; host + development in the same environment is explicitly unsupported.
- Plan for **multi-solution teams**: the single-development-environment model means parallel feature work must be coordinated via source control branching rather than separate dev environments inside a single pipeline.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-007 — Identity & Service Principals
**Context:** Deployed solution objects are owned by the deploying identity—the maker for standard deployments, or the service principal for delegated deployments. Different pipelines and stages can use different service principals, and connectors support service principal authentication where available.
**Decision:** Use service principals for all production-stage deployments to ensure consistent ownership, auditability, and independence from individual maker accounts.
**Status:** Accepted
**Best Practices:**
- Register a **dedicated service principal** per pipeline or per stage rather than sharing one across unrelated workloads, to minimize blast radius if credentials are compromised.
- Grant service principals only the **minimum required permissions**; avoid owner-level access when contributor-level suffices.
- Rotate service principal credentials on a regular schedule and store them in **Azure Key Vault**; reference them via environment variables or secure pipeline configuration.
- For connectors that support it, configure **service principal authentication** to eliminate dependency on individual user connections that break when users leave the organization.
- Audit the **deploying identity** on every run via the automatic audit log stored in the pipelines host; surface findings in Power BI reports for compliance review.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/delegated-deployments-setup

---

_Generated by ADR-Driven Pipeline Agent_
