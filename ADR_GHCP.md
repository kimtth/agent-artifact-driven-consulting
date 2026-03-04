# Architecture Decision Records — Power Platform Pipelines

> Source: [Overview of pipelines in Power Platform](https://learn.microsoft.com/en-us/power-platform/alm/pipelines)  
> Generated: March 4, 2026

---

## Reasoning

This ADR set was derived by fetching and analyzing the official Microsoft Learn documentation for Power Platform Pipelines and applying the following extraction logic:

### Decision Point Identification
Each ADR captures a situation where the documentation either:
1. **Prescribes a specific behavior** (e.g., sequential stage enforcement, managed-only solution deployment) — these become `Accepted` decisions because the platform enforces or strongly recommends them.
2. **Presents an architectural fork** (e.g., cross-tenant deployment, cross-geo control, multi-developer model) — where the platform offers options, the decision records the recommended path and the conditions under which alternatives apply.
3. **Documents a constraint with workarounds** (e.g., single development environment, fixed import behavior) — these are captured to ensure teams are aware of the constraint and plan compensating controls.

### Scoping Rationale
- ADRs were limited to decisions that have **architectural impact** — environment topology, identity model, deployment strategy, governance controls. Operational how-to steps were excluded.
- The `ADR-PPL-NNN` namespace was chosen to scope these records to the Power Platform Pipelines product, leaving room for sibling namespaces (e.g., `ADR-DV3-NNN` for Dataverse, `ADR-AZD-NNN` for Azure DevOps integration).

### Status Assignment
All ADRs are marked `Accepted` because they reflect decisions already encoded in the platform's current behavior or Microsoft's published guidance. Future ADRs triggered by platform changes (e.g., multi-developer environment support, configurable import strategies) should be re-evaluated and their status updated to `Proposed` or `Deprecated` as appropriate.

### Best Practices Derivation
Each best-practice bullet was derived by reasoning from the documented behavior to its operational implication:
- **Positive guidance** (what to do) was extracted from recommended configurations and setup steps.
- **Negative guidance** (what to avoid) was extracted from FAQ answers that describe unsupported combinations or known confusion patterns (e.g., host-as-dev-environment, same solution across multiple pipelines without care).
- **Security hardening** bullets (service principal rotation, least privilege, Key Vault) were added where the documentation identified identity-sensitive features but did not fully prescribe security controls.

---

## Summary Table

| ID | Decision Area | Status |
|----|---------------|--------|
| ADR-PPL-001 | Pipeline Host Environment Type | Accepted |
| ADR-PPL-002 | Managed Environment Enforcement for Pipeline Targets | Accepted |
| ADR-PPL-003 | Deployment Stage Sequencing | Accepted |
| ADR-PPL-004 | Managed vs. Unmanaged Solution Deployment | Accepted |
| ADR-PPL-005 | Pipeline Extensibility Model | Accepted |
| ADR-PPL-006 | Cross-Tenant Deployment Strategy | Accepted |
| ADR-PPL-007 | Service Principal Configuration Per Pipeline and Stage | Accepted |
| ADR-PPL-008 | Environment-to-Host Association Model | Accepted |
| ADR-PPL-009 | Solution Rollback Mechanism | Accepted |
| ADR-PPL-010 | Multi-Developer Team Development Model | Accepted |
| ADR-PPL-011 | Cross-Geo Deployment Control | Accepted |
| ADR-PPL-012 | Solution Import Behavior | Accepted |

---

### ADR-PPL-001 — Pipeline Host Environment Type
**Context:** Power Platform pipelines require a designated host environment that stores pipeline configuration, run history, and solution artifacts. The choice of host environment type affects governance, licensing, and operational risk.  
**Decision:** Use a production environment as the pipelines host; avoid using the default environment as the host for enterprise-scale deployments.  
**Status:** Accepted  
**Best Practices:**
- Designate a dedicated production environment as the pipeline host to ensure stability and data retention of deployment artifacts and run history.
- Do not use the same environment as both the pipeline host and a development or target environment, as this combination is unsupported or not recommended.
- Evaluate the COE Toolkit co-location with the host only if it aligns with organizational policies; it is a valid but optional configuration.
- The host environment does not need to be a Managed Environment, but all other non-development environments in the pipeline must be.  
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-002 — Managed Environment Enforcement for Pipeline Targets
**Context:** Microsoft requires all pipeline target environments (QA, UAT, Production) to be Managed Environments to ensure compliance and governance. Starting February 2026, Microsoft automatically enables Managed Environments on any pipeline target that is not already enabled.  
**Decision:** Enable Managed Environments on all pipeline target environments proactively, either manually or via automatic enforcement in the Power Platform Admin Center pipeline host settings.  
**Status:** Accepted  
**Best Practices:**
- Review all pipeline target environments and enable Managed Environments before the February 2026 Microsoft-enforced rollout to avoid unexpected changes.
- Use the automatic managed environment setting in Power Platform Admin Center (Deployments > Settings) per host to enforce this consistently for new pipelines.
- Developer plan environments used for development or QA testing are exempt from the Managed Environment requirement.
- Licenses granting premium use rights are required for all Managed Environments; plan licensing accordingly.  
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-003 — Deployment Stage Sequencing
**Context:** Organizations need assurance that solutions pass through all quality gates (e.g., QA, UAT) before reaching production. Bypassing stages introduces compliance and quality risks.  
**Decision:** Enforce sequential stage progression for all deployments; pipelines prevent solutions from bypassing any configured stage and protect exported artifacts from tampering.  
**Status:** Accepted  
**Best Practices:**
- Design pipeline stages to reflect the organization's required gating environments (e.g., Dev → QA → Production) and accept that sequential ordering is non-negotiable by design.
- Rely on the platform's tamper-prevention mechanism: the solution artifact is exported once at deployment initiation and the same artifact is promoted through all stages.
- Use approval-based delegated deployments to add human-in-the-loop controls at critical stage transitions.
- Do not attempt to work around stage sequencing by using separate pipelines for the same solution, as this creates confusion in run history and version tracking.  
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-004 — Managed vs. Unmanaged Solution Deployment
**Context:** Power Platform supports both managed and unmanaged solutions. Deploying unmanaged solutions to non-development environments introduces risk of unintended customizations and layering conflicts.  
**Decision:** Deploy only managed solutions to non-development (QA, UAT, Production) environments; use unmanaged solutions exclusively in development environments.  
**Status:** Accepted  
**Best Practices:**
- Always work with unmanaged solutions in development environments and rely on pipelines to export and deploy them as managed solutions to downstream environments.
- Leverage the pipeline host's automatic backup of both managed and unmanaged artifacts for every deployment to support recovery and audit needs.
- Store unmanaged solution backups (automatically saved to the host) in source control by downloading from the pipelines host and committing to GitHub or Azure DevOps.
- Note that pipelines default import behavior is "Upgrade without Overwrite customizations" and does not support switching to an Update strategy at this time.  
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-005 — Pipeline Extensibility Model
**Context:** Enterprise teams often need to integrate Power Platform deployments with existing CI/CD toolchains (Azure DevOps, GitHub Actions) and add custom pre/post deployment logic. Pipelines offer built-in extensibility hooks.  
**Decision:** Use native Power Platform pipelines as the core deployment engine and extend them with Power Automate, Power Platform CLI, and CI/CD tool integrations rather than replacing them with external tooling.  
**Status:** Accepted  
**Best Practices:**
- Use the built-in extensibility hooks (pre/post deployment Power Automate flows) for custom validation, notifications, or gating logic rather than rebuilding deployment orchestration externally.
- Integrate Azure DevOps or GitHub Actions as complementary layers on top of pipelines to handle source control sync, advanced diffing, and branching strategies.
- Use the Power Platform CLI (`pac pipeline`) to trigger and monitor pipeline runs programmatically within CI/CD workflows, keeping maker experiences simple.
- Avoid duplicating pipeline functionality in external tooling; let pipelines handle connection reference configuration, environment variable mapping, and solution packaging.  
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-006 — Cross-Tenant Deployment Strategy
**Context:** Some organizations operate across multiple Microsoft tenants and need to deploy Power Platform solutions between them. Pipelines do not support cross-tenant deployments.  
**Decision:** Use Azure DevOps or GitHub Actions for cross-tenant deployment scenarios; do not rely on Power Platform pipelines for multi-tenant delivery.  
**Status:** Accepted  
**Best Practices:**
- Document cross-tenant deployment requirements early and design a separate CI/CD workflow using Azure DevOps or GitHub Actions with service principal authentication in each tenant.
- Maintain dedicated pipeline configurations per tenant to keep within-tenant governance intact.
- Use Power Platform CLI commands within external pipeline workflows to import solutions into target tenant environments.
- Ensure service principals used for cross-tenant deployments have the minimum required permissions in each tenant (principle of least privilege).  
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-007 — Service Principal Configuration Per Pipeline and Stage
**Context:** Enterprise deployments require fine-grained identity control. Using a single service principal across all pipelines and stages increases blast radius for compromised credentials and limits audit granularity.  
**Decision:** Configure distinct service principals per pipeline and per deployment stage to support least-privilege access, per-stage audit trails, and credential isolation.  
**Status:** Accepted  
**Best Practices:**
- Create dedicated service principals for each pipeline stage (e.g., one for QA deployments, one for Production deployments) to limit the scope of any compromised identity.
- Use delegated deployments with a service principal as the deploying identity for production stages so the deploying identity is well-governed and auditable.
- Rotate service principal credentials on a defined schedule and store secrets in an approved secrets management solution (e.g., Azure Key Vault).
- Verify that service principal connectors are supported for the connectors and custom connectors used in the solution before relying on them for automated deployments.  
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-008 — Environment-to-Host Association Model
**Context:** Each Power Platform environment can only be associated with one pipeline host. This restriction affects how organizations design environment topology and host consolidation strategies.  
**Decision:** Associate each environment with exactly one pipeline host; use a single host per geographic or organizational boundary and link multiple pipelines within that host rather than spanning hosts.  
**Status:** Accepted  
**Best Practices:**
- Plan environment-to-host associations before pipeline creation; re-associating an environment to a different host requires deleting the environment record from the original host and verifying all pipelines remain functional.
- One environment can belong to multiple pipelines under the same host — use this to support multiple solution workstreams without requiring additional hosts.
- When resetting or deleting an environment, immediately delete the corresponding environment record in the pipeline configuration and re-create it to prevent stale references.
- Avoid using the default environment as a host unless explicitly needed; use a dedicated production host environment for enterprise deployments.  
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-009 — Solution Rollback Mechanism
**Context:** Deployments may introduce regressions that require reverting to a known-good solution version. Pipelines store all deployment artifacts in the host, enabling redeployment of prior versions.  
**Decision:** Enable the pipeline rollback setting to allow redeployment of previous solution versions from run history; use this as the primary rollback strategy rather than manual artifact import.  
**Status:** Accepted  
**Best Practices:**
- Enable the rollback/redeploy setting on all pipelines targeting production to ensure prior versions can be quickly restored via the run history view.
- When rollback is disabled, the only workaround is downloading the artifact from the host, incrementing the solution version in `solution.xml`, and manually importing — document this process as a break-glass procedure.
- Test rollback procedures in non-production environments before relying on them in production incidents.
- Combine automatic solution backups (both managed and unmanaged) stored in the host with source control commits for a complete version history and audit trail.  
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-010 — Multi-Developer Team Development Model
**Context:** Teams with multiple developers working on the same solution need a clear development environment strategy. Power Platform pipelines currently support a single development environment per solution.  
**Decision:** Adopt a single development environment per solution as the baseline model; use source control integration via extended pipelines to facilitate multi-developer collaboration and branching.  
**Status:** Accepted  
**Best Practices:**
- Designate a single shared development environment per solution and use source control (GitHub or Azure DevOps) as the collaboration layer for multiple developers to merge contributions before deployment.
- Establish clear ownership and contribution guidelines to prevent conflicts in the shared development environment.
- Extend pipelines with GitHub or Azure DevOps integration to enable branch-based workflows and pull request reviews as a compensating control for the single-dev-environment constraint.
- Monitor the Power Platform release plans for updates to multi-developer isolated environment support and reassess this ADR when the feature becomes available.  
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-011 — Cross-Geo Deployment Control
**Context:** Organizations with environments in multiple geographic regions must decide whether to allow cross-geo solution deployments or enforce regional isolation. Unrestricted cross-geo deployments may violate data residency requirements.  
**Decision:** Disable cross-geo deployments by default and use separate pipeline hosts per geographic region to enforce data residency and regional compliance boundaries; enable cross-geo only when explicitly approved.  
**Status:** Accepted  
**Best Practices:**
- Create separate pipeline hosts for each geographic region (e.g., Europe, North America) when data residency or sovereignty requirements apply, ensuring environments in each region are managed by region-local hosts.
- Enable the Cross-Geo Solution Deployments setting only after completing a data residency impact assessment and obtaining appropriate organizational approval.
- Document the approved cross-geo pipelines and review them during periodic compliance audits.
- Align environment geo assignments with tenant geo policies defined in the Power Platform Admin Center to prevent accidental cross-geo pipeline creation.  
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-012 — Solution Import Behavior
**Context:** Power Platform supports multiple solution import strategies (Update vs. Upgrade, with or without overwriting customizations). The import behavior determines how target environment customizations are preserved or replaced during deployment.  
**Decision:** Accept the pipeline default import behavior of "Upgrade without Overwrite customizations" as the standard deployment strategy; do not apply manual imports that deviate from this default unless a documented exception process is followed.  
**Status:** Accepted  
**Best Practices:**
- Understand the implications of "Upgrade without Overwrite customizations": target environment customizations on components that exist in the solution are preserved, which can mask regressions.
- Document any environment-specific customizations in target environments that may conflict with solution upgrades and review them as part of release planning.
- Use the XML diff capability within target environments (comparing deployed layers) to verify what changed between versions after each deployment.
- Monitor Microsoft release notes for updates to pipeline import behavior options and reassess this ADR when additional import strategies become configurable.  
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines
