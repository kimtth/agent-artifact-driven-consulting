# Product Requirements Document — Power Platform Pipelines

> Source: https://learn.microsoft.com/en-us/power-platform/alm/pipelines

---

## Power Platform ALM Pipelines

**Background:**
Power Platform customers previously required deep ALM expertise and significant effort to implement governed deployment processes for Power Apps solutions. Pipelines democratize application lifecycle management by embedding CI/CD automation directly into the Power Platform service, making automated deployments accessible to admins, makers, and professional developers alike.

**Goals:**
- Reduce the time and expertise required to set up governed, automated ALM processes from days or weeks to minutes.
- Provide makers with an intuitive in-product deployment experience that requires no prior ALM knowledge.
- Enable admins to centrally govern deployment pipelines across citizen-led and pro-developer projects at scale.
- Allow professional developers to integrate and extend pipelines using the Power Platform CLI and external CI/CD tools.
- Ensure solution artifacts are validated, immutably tracked, and auditable throughout the deployment lifecycle.

**Target Audience:**
- **Admins** — Platform administrators responsible for governance, environment management, and organizational ALM policy.
- **Makers** — Citizen developers building Power Apps, Power Automate flows, and other Power Platform solutions without formal ALM backgrounds.
- **Professional Developers** — Pro-code developers who extend pipelines, integrate with external CI/CD systems, and require CLI-based automation.

**Functional Requirements:**
- Admins must be able to configure deployment pipelines with multiple sequential stages (e.g., Development → QA → Production) in a centralized pipelines host environment.
- Makers must be able to initiate solution deployments directly from within their development environments with a guided, click-based experience.
- The system must pre-validate solutions against the target environment before deployment begins, surfacing missing dependencies and configuration errors upfront.
- Connections and environment variables must be configurable before deployment and validated prior to execution, eliminating manual post-deployment steps.
- Developers must be able to list, trigger, and monitor pipeline runs via `pac pipeline` CLI commands.
- The system must prevent stage-skipping so that the same solution artifact progresses through all stages in sequential order.
- Admins must be able to configure approval-based delegated deployments for production-stage promotions.
- The system must automatically export and store both managed and unmanaged solution backups in the pipelines host for every deployment.
- A rollback mechanism must allow admins to redeploy previous solution versions from run history.
- Out-of-the-box analytics and Power BI reports must provide deployment visibility across all pipelines and solutions.

**User Stories:**
- As an admin, I want to configure multi-stage deployment pipelines in minutes so that my team can follow a governed ALM process without manual overhead.
- As an admin, I want to enforce Managed Environments on all pipeline target stages so that compliance standards are automatically met.
- As an admin, I want to require approval before solutions are promoted to production so that I maintain oversight of all production changes.
- As a maker, I want to deploy my solution to QA with a few clicks so that I don't need to understand the underlying ALM infrastructure.
- As a maker, I want pre-deployment validation to catch missing dependencies before I submit so that my deployments succeed on the first attempt.
- As a maker, I want connections and environment variables to be configured or pre-filled for me so that my app works immediately after deployment.
- As a developer, I want to trigger a pipeline deployment with a single `pac pipeline deploy` command so that I can integrate it into my CI/CD scripts.
- As a developer, I want to extend pipeline behavior with Power Automate hooks so that I can add custom pre/post-deployment logic.
- As an admin, I want to roll back to a previous solution version from run history so that I can recover quickly from a faulty deployment.

**Constraints:**
- Pipelines can only deploy solutions within the same tenant; cross-tenant deployments require Azure DevOps or GitHub.
- Each environment may be associated with only one pipelines host at a time.
- Only one solution can be deployed per pipeline run; bulk multi-solution deployments are not currently supported.
- The host environment cannot also serve as a development or target environment.
- Solution import behavior defaults to Upgrade without Overwrite Customizations; advanced import modes are not configurable via pipelines.
- Cross-geo deployments require the Cross-Geo Solution Deployments setting to be explicitly enabled on the host.

**Success Metrics:**
- Reduction in average pipeline setup time from days to under 30 minutes for new admin users.
- 90% or more of maker deployments complete without requiring post-deployment manual intervention on connections or environment variables.
- Zero stage-skipping incidents across all governed pipelines (enforced by the platform).
- 100% of production deployments routed through an approval gate or delegated service principal.
- Deployment failure rate reduced by 30% or more through pre-deployment pre-validation compared to prior manual export/import workflows.
- All deployments produce an automatic audit log entry accessible within the pipelines host.

**Source:** https://learn.microsoft.com/en-us/power-platform/alm/pipelines
