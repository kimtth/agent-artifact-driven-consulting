# Task List — Power Platform ALM Pipeline Service

> Derived from: TDD — Power Platform ALM Pipeline Service  
> Source: https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

### TASK-001 — Provision the Pipelines Host Environment

**Overview:**
A dedicated production Dataverse environment must be created to serve as the pipelines host. This environment stores all pipeline configuration, solution artifacts, run history, and audit logs. It must not be used as a development or target environment.

**Deliverable:** A production Dataverse environment confirmed as the pipelines host with the Deployment Pipeline Configuration app installed.

**Effort:** small

**Dependencies:**
_(none)_

**Acceptance Criteria:**
- A new production environment exists in the Power Platform admin center designated as the pipelines host.
- The Deployment Pipeline Configuration model-driven app is installed and accessible to pipeline admins in the host environment.
- The host environment is not linked as a development or target environment in any pipeline definition.

**References:**
- TDD §High-Level Design — Dataverse Host
- TDD §Deployment Plan

**Out of Scope:**
- Configuring individual pipeline stage definitions (covered in TASK-003).
- Installing or configuring Power BI reports (covered in TASK-007).

**Tips:**
- Use the Power Platform admin center to provision the environment; select "Production" as the environment type.
- The `pac admin create` command can automate host environment provisioning in scripts.

---

### TASK-002 — Register Development and Target Environments as Environment Records

**Overview:**
Development, QA, and Production environments must be linked to the pipelines host by creating environment records in the host's Dataverse tables. Each environment may be associated with only one host; the environment type (Development Environment vs. Target Environment) must be correctly assigned during linking.

**Deliverable:** Environment records for all three tiers (Development, QA, Production) created and verified in the Deployment Pipeline Configuration app.

**Effort:** small

**Dependencies:**
- TASK-001

**Acceptance Criteria:**
- Development environment record exists in the host with type set to "Development Environment."
- QA environment record exists with type set to "Target Environment."
- Production environment record exists with type set to "Target Environment."
- Each environment appears correctly in the Deployment Pipeline Configuration app environment list.

**References:**
- TDD §Data Design — Environment Record Table
- TDD §Functional Requirements

**Out of Scope:**
- Creating environment records for the host environment itself.
- Cross-geo environment associations (requires TASK-006 first).

**Tips:**
- Environment linking can also be done via the Power Platform admin center Deployments section.
- Verify environment types are set correctly before creating pipeline stage definitions to avoid misconfigured pipelines.

---

### TASK-003 — Create Pipeline Definitions with Ordered Stages

**Overview:**
Pipeline definitions map solutions to ordered stage sequences (Development → QA → Production). Each stage references a target environment record. Stage ordering determines promotion path and is enforced by the orchestration engine—no stage-skipping is permitted.

**Deliverable:** At least one pipeline definition with three ordered stages (Development, QA, Production) created and visible in the Deployment Pipeline Configuration app and the maker's development environment.

**Effort:** small

**Dependencies:**
- TASK-002

**Acceptance Criteria:**
- A pipeline definition exists with stages in Development → QA → Production order.
- Each stage references the correct target environment record.
- The pipeline is visible to makers in the Pipelines page within their development environment.
- Attempting to deploy directly to Production without a prior QA stage deployment is rejected by the platform.

**References:**
- TDD §Data Design — Pipeline Configuration Table
- TDD §Functional Requirements — Sequential stages

**Out of Scope:**
- Configuring approval gates (covered in TASK-004).
- Configuring service principal identities per stage (covered in TASK-005).

**Tips:**
- The Deployment Pipeline Configuration app provides a form-based interface for pipeline creation.
- Use `pac pipeline list` after creation to verify the pipeline and its stages are discoverable via CLI.

---

### TASK-004 — Configure Approval Gates for Production Stage

**Overview:**
Approval-based delegated deployments must be enabled for the Production stage to ensure no solution is promoted to production without explicit authorization from a designated approver. Approval configuration is set per pipeline stage in the host.

**Deliverable:** The Production stage of all pipelines configured with an approval gate requiring an authorized approver (user or service principal) before deployment proceeds.

**Effort:** small

**Dependencies:**
- TASK-003

**Acceptance Criteria:**
- The Production stage on all configured pipelines has delegated deployment enabled.
- Submitting a deployment from QA to Production triggers an approval request visible to the designated approver.
- Deployment execution to Production is blocked until the approval is explicitly granted.
- Rejecting the approval cancels the deployment run and records the rejection in the audit log.

**References:**
- TDD §Functional Requirements — Approval gates
- TDD §Security Considerations

**Out of Scope:**
- Approval gates on Development or QA stages (optional; not required per the current design).
- Configuring the approver notification channel (e.g., email, Teams) — handled by the Power Automate extensibility hook in TASK-008.

**Tips:**
- See [delegated deployments setup](https://learn.microsoft.com/en-us/power-platform/alm/delegated-deployments-setup) for step-by-step approval configuration.
- Approval state is stored in the Deployment Run Table and visible in run history.

---

### TASK-005 — Configure Service Principal Identities for Production Deployments

**Overview:**
Production-stage deployments must run under a dedicated service principal rather than the requesting maker's identity. A service principal must be registered in Microsoft Entra ID, granted the required Power Platform permissions, and referenced in the Production stage configuration. Credentials must be stored in Azure Key Vault.

**Deliverable:** A service principal registered and configured as the deploying identity for the Production stage, with credentials stored in Azure Key Vault and referenced via environment variables.

**Effort:** medium

**Dependencies:**
- TASK-004

**Acceptance Criteria:**
- A dedicated Entra ID service principal exists for production pipeline deployments.
- The service principal has the minimum required Power Platform permissions (not owner-level unless required).
- Service principal client secret or certificate is stored in Azure Key Vault; the Key Vault reference is configured in the pipeline stage rather than a hardcoded value.
- A production deployment run shows the service principal (not the maker) as the deploying identity in the audit log.
- Credentials can be rotated in Key Vault without requiring pipeline configuration changes.

**References:**
- TDD §Security Considerations
- TDD §API Design — `pac pipeline deploy`

**Out of Scope:**
- Service principal configuration for Development or QA stages (maker identity is acceptable for these).
- Setting up custom connector service principal authentication (separate from pipeline identity).

**Tips:**
- Use `pac auth create --kind ServicePrincipal` to register the service principal with the Power Platform CLI.
- See [Deploy with a service principal](https://learn.microsoft.com/en-us/power-platform/alm/delegated-deployments-setup#deploy-with-a-service-principal).

---

### TASK-006 — Enforce Managed Environments on All Non-Development Pipeline Targets

**Overview:**
QA and Production environments used as pipeline targets must be enabled as Managed Environments to ensure Power Platform governance controls (DLP policies, admin visibility, compliance) are active. Starting February 2026, Microsoft will auto-enable Managed Environments on any pipeline target not already enabled.

**Deliverable:** All non-development pipeline target environments (QA, Production) confirmed as Managed Environments with the automatic managed environment setting enabled on the host.

**Effort:** small

**Dependencies:**
- TASK-002

**Acceptance Criteria:**
- QA and Production environments are listed as Managed Environments in the Power Platform admin center.
- The automatic managed environment conversion setting is enabled on the pipelines host (Power Platform admin center Deployments > Settings).
- Any new environment added as a pipeline target is automatically converted to a Managed Environment.
- Developer-plan environments used for development are explicitly excluded from the Managed Environment requirement.

**References:**
- TDD §Non-Functional Requirements — Compliance
- ADR-PPL-002 — Governance & Approvals

**Out of Scope:**
- Configuring DLP policies for Managed Environments (separate governance task).
- Converting the host environment itself to a Managed Environment (optional, not required).

**Tips:**
- Enable Managed Environments manually via the Power Platform admin center or set the automatic conversion toggle to avoid the February 2026 forced enablement.

---

### TASK-007 — Set Up Pipeline Analytics and Power BI Reports

**Overview:**
Out-of-the-box Power BI reports must be enabled within the pipelines app to provide deployment visibility for admins. These reports are embedded in the Deployment Pipeline Configuration app and source data from the Dataverse pipelines host tables.

**Deliverable:** Power BI reports accessible within the Deployment Pipeline Configuration app showing deployment success rates, stage durations, and failure breakdowns per pipeline.

**Effort:** small

**Dependencies:**
- TASK-001

**Acceptance Criteria:**
- Power BI reports are visible and load successfully within the Deployment Pipeline Configuration app.
- Reports display data for at least one completed pipeline run.
- Admins can filter reports by pipeline, solution, and environment.
- Reports are accessible only to users with the Deployment Pipeline Administrator security role.

**References:**
- TDD §Monitoring / Observability
- TDD §Technology Stack — Power BI

**Out of Scope:**
- Creating custom Power BI reports beyond out-of-the-box templates (optional extension).
- Integrating pipeline events with external monitoring systems (covered in TASK-008).

**Tips:**
- See [Reporting overview for model-driven apps](https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/reporting-overview) for report embedding guidance.

---

### TASK-008 — Implement Pipeline Extensibility Hooks via Power Automate

**Overview:**
Pre-deployment and post-deployment extensibility hooks must be implemented using Power Automate flows triggered by pipeline events. These hooks enable custom notifications (e.g., Teams messages, email), ITSM ticket creation, and custom validation steps without modifying first-party pipeline logic.

**Deliverable:** Power Automate flows for at least pre-deployment notification and post-deployment status notification, triggered by pipeline events and sending messages to the configured notification channel.

**Effort:** medium

**Dependencies:**
- TASK-003

**Acceptance Criteria:**
- A Power Automate flow triggers on pipeline deployment request submitted and sends a notification to the designated channel (Teams or email).
- A Power Automate flow triggers on pipeline deployment completed (success or failure) and sends a status summary notification.
- Flows execute without errors for both successful and failed deployment runs.
- Flow run history is accessible in the Power Automate maker portal for debugging.
- Notifications include: solution name, pipeline name, stage, requesting identity, and deployment status.

**References:**
- TDD §API Design — Extensibility hook (Power Automate)
- TDD §Monitoring / Observability

**Out of Scope:**
- Integrating with external ITSM systems such as ServiceNow or Jira (can be added as a follow-on extension).
- Modifying first-party pipeline logic or tables via the extensibility hook.

**Tips:**
- Use the [pipelines extensibility](https://learn.microsoft.com/en-us/power-platform/alm/extend-pipelines) reference to find available trigger events.
- Use Power Automate's `Post message in a chat or channel` action for Teams notifications.
