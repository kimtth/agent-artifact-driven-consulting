# Architecture Decision Records

> Source: [https://learn.microsoft.com/en-us/power-platform/alm/pipelines](https://learn.microsoft.com/en-us/power-platform/alm/pipelines)  
> Generated: March 04, 2026

---

## Summary Table

| ID | Decision Area | Status |
|----|---------------|--------|
| ADR-PPL-001 | Deployment Model | Accepted |
| ADR-PPL-002 | Environment Strategy | Accepted |
| ADR-PPL-003 | Governance Model | Accepted |
| ADR-PPL-004 | Ci/Cd Integration | Accepted |
| ADR-PPL-005 | Identity And Security | Accepted |
| ADR-PPL-006 | Approval And Control | Accepted |
| ADR-PPL-007 | Rollback Strategy | Accepted |
| ADR-PPL-008 | Compliance And Managed Environments | Accepted |
| ADR-PPL-009 | Artifact Management | Accepted |
| ADR-PPL-010 | Cross-Region Deployment | Accepted |

---

### ADR-PPL-001 — Deployment Model
**Context:** Power Platform solutions require a consistent, governed deployment approach that works for both citizen developers and professional teams. Choosing a primary deployment mechanism affects usability, compliance, and long-term ALM sustainability.  
**Decision:** Adopt first-party Power Platform Pipelines as the primary solution deployment mechanism instead of relying exclusively on external CI/CD tools.  
**Status:** Accepted  
**Best Practices:**
- Configure Power Platform Pipelines as the default deployment path for all solutions.
- Educate makers and developers to initiate deployments from in-product pipeline experiences.
- Use managed solutions for all non-development deployments through pipelines.
- Reserve external CI/CD tools for advanced scenarios that cannot be met by built-in pipelines alone.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-002 — Environment Strategy
**Context:** A clear environment strategy is required to ensure safe progression of changes from development to production. Improper environment linkage can lead to bypassed controls and deployment errors.  
**Decision:** Use a dedicated production host environment with linked development and target environments that enforce stage-based progression.  
**Status:** Accepted  
**Best Practices:**
- Designate a single production environment as the pipeline host.
- Link development environments as source environments and QA/production as target environments.
- Ensure solutions progress sequentially through pipeline stages.
- Avoid using the same environment for both development and pipeline hosting.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-003 — Governance Model
**Context:** Enterprise ALM requires centralized oversight to ensure compliance, auditability, and consistency across deployments. Without governance, deployments risk bypassing required controls.  
**Decision:** Enable centralized admin governance of deployments with enforced stage order, audit logging, and controlled pipeline configuration.  
**Status:** Accepted  
**Best Practices:**
- Assign Deployment Pipeline Administrator roles to designated admins only.
- Configure pipelines to enforce sequential stage execution.
- Review audit logs regularly to track deployment history and changes.
- Use out-of-the-box analytics and reports to monitor pipeline activity.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-004 — Ci/Cd Integration
**Context:** Some teams require advanced automation, source control integration, or cross-system workflows beyond native capabilities. Integrating pipelines with external CI/CD tools enables these advanced scenarios without abandoning native governance.  
**Decision:** Integrate Power Platform Pipelines with external CI/CD tools using pipeline extensibility and the Power Platform CLI when advanced scenarios are required.  
**Status:** Accepted  
**Best Practices:**
- Use the Power Platform CLI to list and run pipelines programmatically.
- Integrate pipelines with Azure DevOps or GitHub only where justified by requirements.
- Keep core deployment orchestration within Power Platform Pipelines.
- Document and standardize any external CI/CD integrations.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-005 — Identity And Security
**Context:** Deployment identity determines ownership, accountability, and security of deployed artifacts. Clear identity handling is essential for secure and auditable deployments.  
**Decision:** Support delegated deployments using service principals or users with ownership of deployed artifacts tied to the deploying identity.  
**Status:** Accepted  
**Best Practices:**
- Configure delegated deployments for production environments.
- Use service principals for automated or non-interactive deployments.
- Limit deployment permissions to approved identities only.
- Regularly review ownership of deployed solution objects.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-006 — Approval And Control
**Context:** Production deployments require additional safeguards to prevent unauthorized or premature releases. Approval mechanisms ensure compliance and risk management.  
**Decision:** Require approval-based delegated deployments for production releases and prevent bypassing of pipeline stages.  
**Status:** Accepted  
**Best Practices:**
- Enable approval requirements for production stages.
- Ensure solutions cannot skip QA or other intermediate stages.
- Use delegated deployments to separate requesters from approvers.
- Periodically audit approval configurations for correctness.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-007 — Rollback Strategy
**Context:** Deployment failures or defects require a safe and controlled way to restore previous versions. A defined rollback strategy reduces downtime and operational risk.  
**Decision:** Enable redeployment of previously exported solution artifacts from pipeline run history to support controlled rollback.  
**Status:** Accepted  
**Best Practices:**
- Enable pipeline settings that allow redeployment of past solution versions.
- Document rollback procedures for support and operations teams.
- Test rollback scenarios periodically in non-production environments.
- Retain pipeline artifacts according to defined retention policies.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-008 — Compliance And Managed Environments
**Context:** Compliance, monitoring, and licensing requirements depend on environments being properly configured. Managed Environments provide standardized governance controls.  
**Decision:** Enforce Managed Environments for all pipeline target environments.  
**Status:** Accepted  
**Best Practices:**
- Enable Managed Environments for QA and production pipeline targets.
- Use automatic Managed Environment enforcement for new pipelines.
- Verify licensing requirements for all Managed Environments.
- Monitor Microsoft notifications regarding Managed Environment enforcement changes.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-009 — Artifact Management
**Context:** Reliable artifact handling is critical for traceability, rollback, and compliance. Manual artifact management increases risk and operational overhead.  
**Decision:** Rely on Power Platform Pipelines to automatically export and store managed and unmanaged solution artifacts for every deployment.  
**Status:** Accepted  
**Best Practices:**
- Use pipeline-hosted artifacts as the source of truth for deployments.
- Avoid manual solution exports outside pipelines for release purposes.
- Leverage stored artifacts for rollback and auditing.
- Define retention policies for pipeline artifact data.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### ADR-PPL-010 — Cross-Region Deployment
**Context:** Cross-region deployments introduce compliance, latency, and data residency considerations. Explicit control is required to prevent unintended cross-geo movement.  
**Decision:** Allow cross-geo solution deployments only when explicitly enabled in the pipeline host.  
**Status:** Accepted  
**Best Practices:**
- Disable cross-geo deployments by default in pipeline hosts.
- Enable cross-geo settings only after compliance review.
- Use separate pipeline hosts for different geographic regions when required.
- Document regional deployment policies for admins and developers.
**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---
