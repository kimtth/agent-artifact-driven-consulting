# Technical Design Document — Power Platform Pipelines

> Source: https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

## Power Platform ALM Pipeline Service

**Overview:**
Power Platform Pipelines is a first-party, platform-native CI/CD service embedded in the Power Platform and Dynamics 365 service fabric. It orchestrates solution lifecycle management across sequential deployment stages (Development → QA → Production) through a centralized Dataverse-backed host environment, exposing governance controls to admins, an in-product UI to makers, and a CLI surface to professional developers.

**Background:**
Before Pipelines, Power Platform ALM required users to manually export solutions, download artifacts, configure connection references and environment variables, and import into each target environment—steps that demanded substantial ALM expertise and were error-prone. The existing tooling (ALM Accelerator, Azure DevOps templates) addressed pro-dev needs but remained out of reach for citizen developers. Pipelines addresses this gap by embedding the entire deployment orchestration within the product, backed by Dataverse tables for state and artifact storage, and surfaced through native Power Apps and Power Platform CLI experiences.

**Technical Goals:**
- Provide a platform-managed deployment orchestration engine that executes end-to-end solution promotion without requiring users to interact with multiple environments manually.
- Enforce immutability of solution artifacts from submission through all pipeline stages to prevent tampering or environment-specific drift.
- Persist all deployment state, artifacts, and audit logs in the Dataverse pipelines host to enable rollback, analytics, and compliance reporting.
- Expose a CLI command group (`pac pipeline`) for programmatic invocation, enabling integration with external CI/CD systems (Azure DevOps, GitHub Actions).
- Support approval-based delegated deployments with configurable service principal identities per pipeline stage.

**Functional Requirements:**
- The system must accept a solution from a development environment, export it (managed + unmanaged), and store both artifacts in the pipelines host Dataverse tables.
- Deployment stages must be executed sequentially; the same artifact exported at submission time must be used for all downstream stages.
- Pre-deployment validation must check for missing dependencies, connection reference gaps, and environment variable mismatches against the target environment before execution begins.
- Connections and environment variables must be resolved and validated at deployment submission time, not post-deployment.
- The system must support approval gates that pause pipeline progression at a configured stage until an authorized approver (user or service principal) explicitly approves.
- CLI integration (`pac pipeline list`, `pac pipeline deploy`) must expose pipeline metadata and trigger deployments with the same governance as the in-product UI.
- A rollback operation must allow redeployment of any previously deployed solution version from the run history stored in the host.
- Cross-geo deployments must be blocked by default and gated behind an explicit admin opt-in setting on the host.

**Non-Functional Requirements:**
- **Security:** All deployment operations must be executed under the identity of the requesting maker or delegated service principal; no shared system credential must be used for deployment execution. Service principal credentials must be stored and resolved securely, not hardcoded in pipeline configuration.
- **Compliance:** All deployments must produce an immutable audit log entry in the pipelines host, accessible to admins for governance and compliance review.
- **Reliability:** The pipelines orchestration engine must be hosted in the Power Platform service fabric with the same SLA guarantees as other platform services; transient failures during deployment must surface clear error states with actionable guidance.
- **Performance:** Pre-deployment validation must complete within a timeframe that does not meaningfully delay the maker deployment submission experience (target: under 60 seconds for typical solution sizes).
- **Scalability:** The Dataverse pipelines host must be sized as a production environment capable of supporting concurrent pipeline runs across multiple solutions and stages without resource contention.

**High-Level Design:**
The system consists of three primary layers:
1. **Orchestration Engine** — A platform-native service that manages pipeline run state machines, coordinates stage transitions, enforces approval gates, and invokes the import/export operations against Power Platform environments.
2. **Dataverse Host** — A dedicated production Dataverse environment containing pipeline configuration tables, solution artifact storage (managed + unmanaged exports), run history, audit logs, and Power BI–linked reporting data.
3. **Surface Layer** — Three access surfaces: the in-product Pipelines UI within Power Apps (maker experience), the Deployment Pipeline Configuration model-driven app (admin experience), and the `pac pipeline` CLI command group (developer experience).

Environments are linked to the host via environment records stored in the host's Dataverse tables. Each pipeline defines an ordered set of stages; each stage references a target environment. The orchestration engine reads stage definitions, executes pre-validation, requests approvals where configured, and drives solution import into target environments.

**Data Design:**
- **Pipeline Configuration Table** — Stores pipeline definitions: name, stage ordering, linked environments, approval settings, and service principal references per stage.
- **Environment Record Table** — Stores the mapping between Power Platform environments and the pipelines host; each environment may belong to only one host.
- **Deployment Run Table** — Stores run metadata: solution name, version, requesting identity, stage progression, timestamps, status, and approval events.
- **Solution Artifact Table** — Stores binary references (or direct storage) to managed and unmanaged solution exports, keyed by run ID and solution version.
- **Audit Log Table** — Immutable append-only records of every deployment action, approver identity, and stage transition.

**API Design:**
- `pac pipeline list` — Returns pipeline metadata (name, stages, environments, readiness) for pipelines associated with the current environment context.
- `pac pipeline deploy --pipeline-id <id> --solution-name <name> [--parameters-file <path>]` — Submits a deployment request for the specified solution through the named pipeline; blocks or returns a run ID for async polling.
- **Extensibility hook (Power Automate)** — Pre-deployment and post-deployment events are emitted as triggers consumable by Power Automate flows, enabling custom validation, notification, and ITSM integrations.
- **Deployment Pipeline Configuration app** — Model-driven app API surface for admin CRUD operations on pipeline definitions, stage configuration, environment records, and approval settings.

**Technology Stack:**
- Power Platform service fabric (orchestration engine hosting)
- Dataverse (state storage, artifact storage, audit logging)
- Power Apps model-driven app (Deployment Pipeline Configuration admin UI)
- Power Apps canvas / native solution experience (maker deployment UI)
- Power Platform CLI (`pac pipeline` command group)
- Power BI (out-of-the-box analytics reports embedded in the pipelines app)
- Power Automate (extensibility hooks for pre/post-deployment events)
- Azure DevOps / GitHub Actions (optional external CI/CD integration via `pac pipeline deploy`)

**Security Considerations:**
- Deployment operations must run under the requesting maker identity or an explicitly configured delegated service principal; no elevated shared credential must be used.
- Service principal credentials must be stored in Azure Key Vault and referenced via environment variables in pipeline configuration, never hardcoded.
- The **Deployment Pipeline Administrator** security role must be assigned by a Dataverse system administrator and granted only to designated pipeline operators.
- Managed Environments must be enforced on all non-development pipeline targets to apply Power Platform governance controls (DLP policies, tenant isolation, admin visibility).
- Cross-geo deployments are disabled by default; enabling them requires explicit admin action in the pipelines host settings.
- All audit log entries are immutable and must not be deletable by pipeline operators; only bulk retention delete jobs scoped to aged records by admins are permitted.

**Scalability / Performance:**
- The pipelines host must be provisioned as a production Dataverse environment to support the concurrent load of multiple pipeline runs across large solution portfolios.
- Pre-deployment validation is executed against the target environment API; solution size and complexity directly affect validation latency, so large solutions (>50 components) should be profiled.
- Bulk delete jobs on the Dataverse host must be scheduled during off-peak hours to avoid contention with active pipeline runs.
- Single-solution-per-run constraint is a current architectural limitation; teams with large multi-solution deployments must sequence pipeline submissions or use a Power Automate orchestration flow.
- The `pac pipeline deploy` CLI command supports async invocation with run-ID polling to avoid blocking long-running deployments in CI/CD scripts.

**Testing Strategy:**
- **Unit testing** — Validate individual pipeline stage configurations, environment record associations, and approval gate configurations using Dataverse test utilities.
- **Integration testing** — End-to-end pipeline runs from a development environment through QA to Production in a dedicated test tenant, covering pre-validation failures, approval flows, and rollback scenarios.
- **Contract testing** — Validate that `pac pipeline` CLI commands produce documented outputs and honor all parameter contracts across CLI versions.
- **Regression testing** — Run the full pipeline suite against a known solution library after each platform release to detect regressions in solution import behavior.
- **Security testing** — Verify that deployment operations cannot be executed under identities lacking the Deployment Pipeline Administrator role, and that cross-tenant and cross-geo blocks are enforced.

**Deployment Plan:**
Pipelines is a first-party platform feature delivered as part of the Power Platform service release train. Configuration is performed by admins via the Deployment Pipeline Configuration model-driven app in the designated pipelines host environment. No separate installation is required; enablement consists of: (1) provisioning a production host environment, (2) installing the Deployment Pipeline Configuration app, (3) linking development and target environments as environment records, and (4) creating pipeline definitions with stage ordering and approval settings. CLI tooling is distributed via the Power Platform CLI (`pac`) which is available cross-platform via npm, dotnet tool, or the Power Platform VS Code extension.

**Monitoring / Observability:**
- Out-of-the-box **Power BI reports** embedded in the pipelines app provide deployment success rates, stage durations, and failure breakdowns per pipeline, solution, and environment.
- **Dataverse audit logs** capture every deployment action, approver identity, stage transition, and failure event with timestamps and requesting identity.
- **Run history view** in the Pipelines page surfaces real-time and historical run status, enabling makers and admins to monitor active deployments and drill into failures.
- **Power Platform Admin Center** dashboards provide environment health and Managed Environment compliance status across all pipeline-linked environments.
- Extend observability by consuming pipeline extensibility hooks in Power Automate to push events to external monitoring systems (e.g., Azure Monitor, PagerDuty, ServiceNow).

**Out of Scope:**
- Cross-tenant deployments (must use Azure DevOps or GitHub for this scenario).
- Multi-solution bulk deployments in a single pipeline run (one solution per run is the current constraint).
- Custom solution import behaviors such as Update vs. Upgrade mode selection (defaults to Upgrade without Overwrite Customizations).
- Pipeline runs from managed solutions, the default solution, or target environments (only unmanaged solutions in development environments are supported).
- Data migration as part of pipeline deployments (Dataverse table data is not included in solution exports).

**Alternatives Considered:**
- **ALM Accelerator** — Provides richer pro-dev ALM capabilities (source control integration, granular diffs, advanced test orchestration) but requires external tooling (Azure DevOps, GitHub) and significant setup effort; not accessible to citizen developers without admin assistance. Pipelines was chosen for its in-product, no-external-tool experience.
- **Manual export/import** — The legacy approach requiring multi-step manual operations across environments; eliminated in favor of Pipelines due to high error rates, lack of audit trails, and inability to enforce governance at scale.
- **Azure DevOps Power Platform Build Tools** — Powerful for pro-dev scenarios requiring fine-grained pipeline scripting, but too complex for maker audiences and lacking in-product integration; retained as an extension path via `pac pipeline deploy` integration.

**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines
