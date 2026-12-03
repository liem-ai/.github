# Repository Registry

The planned LIEM AI repository ecosystem. This page is the readable form of
[`registry/repositories.json`](../registry/repositories.json), which is the
canonical, machine-readable source. When the two differ, the JSON is right
and this page must be regenerated or corrected.

LIEM AI is in research and development. **Status** means: `active` exists
on GitHub; `scaffolded` has a local scaffold prepared for publishing;
`planned` has not been created. Of the 28 repositories, one is active, eight
are scaffolded, and nineteen are planned.

## Rules

- Repository names are unique.
- Every dependency names another registry entry.
- The dependency graph is acyclic. Dependencies are planned build and
  runtime dependencies; a repository may be *evaluated by* or *documented
  in* another without depending on it.
- Repositories are private unless listed as public. Only `.github` is public.
- No repository has an approved open-source license.
- Adding or re-scoping a repository needs an ADR in `liem-architecture`.

Run `python scripts/validate_workspace.py --workspace ..` to check these rules.

## Summary

| Repository | Division | Description | Visibility | Priority | Phase | Status |
|---|---|---|---|---|---|---|
| `liem-core` | A | Engineering language models and reasoning | private | P0 | 2 | scaffolded |
| `liem-vision` | A | Engineering vision-language models | private | P0 | 2 | scaffolded |
| `liem-geometry` | A | CAD, spatial reasoning and native 3D intelligence | private | P2 | 3 | planned |
| `liem-physics` | A | Physics-informed AI and simulation intelligence | private | P3 | 7 | planned |
| `liem-temporal` | A | Industrial time-series and sensor intelligence | private | P3 | 7 | planned |
| `liem-embeddings` | A | Engineering multimodal representation learning | private | P2 | 3 | planned |
| `liem-agents` | B | Agentic engineering workflows | private | P1 | 3 | planned |
| `liem-knowledge` | B | RAG, GraphRAG and enterprise knowledge | private | P1 | 3 | planned |
| `liem-verify` | B | Engineering verification and uncertainty | private | P1 | 3 | planned |
| `liem-connect` | B | Enterprise connectors and MCP integrations | private | P2 | 5 | planned |
| `liem-tools` | B | Engineering tools and deterministic calculations | private | P0 | 2 | scaffolded |
| `liem-data` | B | Dataset processing and data governance | private | P0 | 2 | scaffolded |
| `liem-platform` | C | Unified enterprise engineering workspace | private | P0 | 4 | scaffolded |
| `liem-design` | C | Engineering design and optimization | private | P3 | 7 | planned |
| `liem-manufacturing` | C | Manufacturing intelligence and process planning | private | P2 | 5 | planned |
| `liem-quality` | C | Inspection and quality intelligence | private | P3 | 7 | planned |
| `liem-operations` | C | Industrial operations and maintenance | private | P3 | 8 | planned |
| `liem-edge` | C | Local and private industrial AI deployment | private | P2 | 5 | planned |
| `liem-sdk` | D | Developer SDKs and API clients | private | P2 | 5 | planned |
| `liem-bench` | D | Engineering model benchmarking | private | P0 | 2 | scaffolded |
| `liem-research` | D | Research experiments and publications | private | P2 | 3 | planned |
| `liem-cookbook` | D | Developer tutorials and implementation examples | private | P3 | 6 | planned |
| `.github` | E | Organization profile and shared standards | public | P0 | 0 | active |
| `liem-company` | E | Confidential business and product strategy | private | P0 | 0 | scaffolded |
| `liem-architecture` | E | Master technical architecture | private | P0 | 1 | scaffolded |
| `liem-infrastructure` | E | Deployment, compute and CI/CD infrastructure | private | P1 | 2 | planned |
| `liem-security` | E | Security architecture and enterprise governance | private | P1 | 1 | planned |
| `liem-website` | E | Official company website | private | P2 | 4 | planned |

Priority: P0 is needed for the initial workspace; P1 to P3 follow in order.
Phase is the development phase in which substantive work is expected to begin.

## Division A: Foundation Model Research

### `liem-core`

Engineering language models and reasoning.

- **Business purpose:** Provide the language and reasoning capability that every LIEM product depends on, reducing long-term reliance on third-party general-purpose models.
- **Technical responsibilities:**
  - Evaluation and adaptation of base language models for engineering tasks
  - Fine-tuning, continued pretraining and post-training methods
  - Tool-calling behaviour, reasoning methods, quantization and inference interfaces
- **Boundaries:**
  - Does not implement engineering calculations (liem-tools) or benchmark suites (liem-bench)
  - Does not own datasets or data pipelines (liem-data)
  - Does not contain product or application code (liem-platform)
- **Planned dependencies:** `liem-architecture`, `liem-data`
- **Recommended visibility:** private
- **Priority and phase:** P0, phase 2
- **Status:** scaffolded
- **Expected deliverables:** Base-model evaluation reports; Training and inference package; Model cards
- **Responsible discipline:** ML research engineering (language models)
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-vision`

Engineering vision-language models.

- **Business purpose:** Enable understanding of technical drawings, diagrams and industrial imagery, the dominant visual formats of engineering work.
- **Technical responsibilities:**
  - Technical drawing, diagram and chart understanding research
  - OCR, layout analysis, dimension and GD&T extraction pipelines
  - Vision-language model training, grounding, evaluation and inference interfaces
- **Boundaries:**
  - Does not own native 3D geometry models (liem-geometry)
  - Does not ship production inspection systems (liem-quality)
  - Does not own datasets (liem-data) or benchmark definitions (liem-bench)
- **Planned dependencies:** `liem-architecture`, `liem-data`
- **Recommended visibility:** private
- **Priority and phase:** P0, phase 2
- **Status:** scaffolded
- **Expected deliverables:** Vision baseline evaluation reports; Drawing-understanding pipeline package; Model cards
- **Responsible discipline:** ML research engineering (computer vision and vision-language)
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-geometry`

CAD, spatial reasoning and native 3D intelligence.

- **Business purpose:** Give LIEM models direct understanding of CAD geometry rather than rendered approximations of it.
- **Technical responsibilities:**
  - Encoders for B-rep, mesh and point-cloud representations
  - Spatial and geometric reasoning research
  - Geometry-language alignment
- **Boundaries:**
  - Does not own deterministic CAD kernels or STEP parsing (liem-tools)
  - Does not own design products (liem-design)
- **Planned dependencies:** `liem-data`, `liem-tools`
- **Recommended visibility:** private
- **Priority and phase:** P2, phase 3
- **Status:** planned
- **Expected deliverables:** Geometry encoder research prototypes; Geometry evaluation reports
- **Responsible discipline:** ML research engineering (geometric deep learning)
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-physics`

Physics-informed AI and simulation intelligence.

- **Business purpose:** Accelerate simulation-driven engineering decisions with learned surrogates whose validity range is explicit.
- **Technical responsibilities:**
  - Physics-informed and surrogate modelling research
  - Learning from simulation fields
  - Validity-range and error characterisation of surrogates
- **Boundaries:**
  - Does not replace validated solvers; solver adapters live in liem-tools
  - Does not make design decisions (liem-design)
- **Planned dependencies:** `liem-data`, `liem-tools`
- **Recommended visibility:** private
- **Priority and phase:** P3, phase 7
- **Status:** planned
- **Expected deliverables:** Surrogate model research prototypes; Surrogate validation reports
- **Responsible discipline:** Scientific machine learning
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-temporal`

Industrial time-series and sensor intelligence.

- **Business purpose:** Extend LIEM from design-time engineering into the operating life of industrial equipment.
- **Technical responsibilities:**
  - Time-series and sensor representation learning
  - Anomaly and condition modelling research
  - Alignment of temporal signals with engineering context
- **Boundaries:**
  - Does not own operations products (liem-operations)
  - Does not own plant connectivity (liem-connect)
- **Planned dependencies:** `liem-data`
- **Recommended visibility:** private
- **Priority and phase:** P3, phase 7
- **Status:** planned
- **Expected deliverables:** Time-series model research prototypes; Temporal evaluation reports
- **Responsible discipline:** ML research engineering (time series)
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-embeddings`

Engineering multimodal representation learning.

- **Business purpose:** Provide shared representations that make engineering knowledge searchable and comparable across modalities.
- **Technical responsibilities:**
  - Text, image and geometry embedding models for engineering content
  - Cross-modal alignment research
  - Embedding evaluation and versioning
- **Boundaries:**
  - Does not own retrieval systems or indexes (liem-knowledge)
  - Does not own generative models (liem-core, liem-vision)
- **Planned dependencies:** `liem-data`
- **Recommended visibility:** private
- **Priority and phase:** P2, phase 3
- **Status:** planned
- **Expected deliverables:** Embedding model evaluations; Versioned embedding interfaces
- **Responsible discipline:** ML research engineering (representation learning)
- **License decision:** proprietary-default; no license file; founder decision pending

## Division B: Intelligence Infrastructure

### `liem-agents`

Agentic engineering workflows.

- **Business purpose:** Turn models, tools and knowledge into repeatable multi-step engineering workflows with human checkpoints.
- **Technical responsibilities:**
  - Structured orchestration of engineering tasks
  - Planning, tool selection and state management
  - Human-approval checkpoints and execution traces
- **Boundaries:**
  - Does not implement tools (liem-tools) or models (liem-core, liem-vision)
  - Does not decide verification outcomes (liem-verify)
- **Planned dependencies:** `liem-core`, `liem-tools`, `liem-knowledge`, `liem-verify`
- **Recommended visibility:** private
- **Priority and phase:** P1, phase 3
- **Status:** planned
- **Expected deliverables:** Orchestration runtime; Reference engineering workflows
- **Responsible discipline:** AI systems engineering
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-knowledge`

RAG, GraphRAG and enterprise knowledge.

- **Business purpose:** Ground LIEM outputs in each customer's own standards, documents and engineering history.
- **Technical responsibilities:**
  - Document indexing and retrieval
  - Knowledge-graph construction and graph-based retrieval
  - Citation and evidence references with tenant isolation
- **Boundaries:**
  - Does not train embedding models (liem-embeddings)
  - Does not own source-system connectors (liem-connect)
- **Planned dependencies:** `liem-architecture`, `liem-data`, `liem-embeddings`
- **Recommended visibility:** private
- **Priority and phase:** P1, phase 3
- **Status:** planned
- **Expected deliverables:** Retrieval service; Evidence reference format implementation
- **Responsible discipline:** Search and knowledge engineering
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-verify`

Engineering verification and uncertainty.

- **Business purpose:** Make LIEM outputs trustworthy enough for engineering use by checking them and stating what remains uncertain.
- **Technical responsibilities:**
  - Deterministic re-checking of model claims
  - Unit, constraint and consistency checks
  - Uncertainty reporting and verification status assignment
- **Boundaries:**
  - Does not implement the underlying calculations (liem-tools)
  - Does not define benchmarks (liem-bench)
- **Planned dependencies:** `liem-architecture`, `liem-tools`
- **Recommended visibility:** private
- **Priority and phase:** P1, phase 3
- **Status:** planned
- **Expected deliverables:** Verification service; Verification status specification implementation
- **Responsible discipline:** Verification and reliability engineering
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-connect`

Enterprise connectors and MCP integrations.

- **Business purpose:** Fit LIEM into the CAD, PLM, ERP and document systems that customers already operate.
- **Technical responsibilities:**
  - Connectors to enterprise engineering systems
  - Model Context Protocol servers and clients
  - Credential handling and permission mapping for connected systems
- **Boundaries:**
  - Does not index or retrieve content (liem-knowledge)
  - Does not define security policy (liem-security)
- **Planned dependencies:** `liem-architecture`, `liem-security`
- **Recommended visibility:** private
- **Priority and phase:** P2, phase 5
- **Status:** planned
- **Expected deliverables:** Connector framework; Initial enterprise connectors
- **Responsible discipline:** Integration engineering
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-tools`

Engineering tools and deterministic calculations.

- **Business purpose:** Provide calculations that are correct by construction, so numerical engineering results never depend on a language model's arithmetic.
- **Technical responsibilities:**
  - Unit-aware engineering mathematics and mechanical calculations
  - Geometry analysis, STEP processing and manufacturing rules
  - Tool registry with validated, structured inputs and outputs
- **Boundaries:**
  - Does not contain learned models (Division A)
  - Does not orchestrate multi-step workflows (liem-agents)
  - Does not decide overall verification status of a report (liem-verify)
- **Planned dependencies:** `liem-architecture`
- **Recommended visibility:** private
- **Priority and phase:** P0, phase 2
- **Status:** scaffolded
- **Expected deliverables:** Tool interface and registry; Documented, tested calculation packages
- **Responsible discipline:** Engineering software (mechanical and computational)
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-data`

Dataset processing and data governance.

- **Business purpose:** Ensure every dataset used by LIEM has known provenance, a reviewed license and a reproducible version.
- **Technical responsibilities:**
  - Dataset ingestion, manifests, provenance and license records
  - Document, CAD and image processing pipelines
  - Deduplication, quality validation, leakage-safe splitting and versioning
- **Boundaries:**
  - Does not train models (Division A)
  - Does not define benchmark tasks or scoring (liem-bench)
  - Does not store customer data in the repository
- **Planned dependencies:** `liem-architecture`
- **Recommended visibility:** private
- **Priority and phase:** P0, phase 2
- **Status:** scaffolded
- **Expected deliverables:** Dataset manifest schema; Processing pipelines; Dataset cards
- **Responsible discipline:** Data engineering and data governance
- **License decision:** proprietary-default; no license file; founder decision pending

## Division C: Commercial Products

### `liem-platform`

Unified enterprise engineering workspace.

- **Business purpose:** Deliver LIEM capabilities to engineering teams as one product with projects, permissions, evidence and approvals.
- **Technical responsibilities:**
  - Web application and backend services
  - Organizations, permissions, projects and document management
  - Model-provider abstraction, audit logging and report generation
- **Boundaries:**
  - Does not train models or implement engineering calculations
  - Consumes other repositories only through documented contracts
- **Planned dependencies:** `liem-architecture`, `liem-agents`, `liem-knowledge`, `liem-verify`, `liem-tools`, `liem-connect`, `liem-security`
- **Recommended visibility:** private
- **Priority and phase:** P0, phase 4
- **Status:** scaffolded
- **Expected deliverables:** Product requirements and architecture; Integrated prototype
- **Responsible discipline:** Full-stack product engineering
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-design`

Engineering design and optimization.

- **Business purpose:** Support design exploration and optimization as a product capability on the platform.
- **Technical responsibilities:**
  - Design review and optimization workflows
  - Design-space exploration features
- **Boundaries:**
  - Builds on liem-platform; does not duplicate platform services
  - Does not own geometry models (liem-geometry)
- **Planned dependencies:** `liem-platform`, `liem-geometry`
- **Recommended visibility:** private
- **Priority and phase:** P3, phase 7
- **Status:** planned
- **Expected deliverables:** Design product module
- **Responsible discipline:** Product engineering (design engineering domain)
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-manufacturing`

Manufacturing intelligence and process planning.

- **Business purpose:** Extend manufacturability review into process planning for discrete manufacturers.
- **Technical responsibilities:**
  - Manufacturability and process-planning workflows
  - Manufacturing rule management features
- **Boundaries:**
  - Builds on liem-platform; does not duplicate platform services
  - Rule evaluation logic lives in liem-tools
- **Planned dependencies:** `liem-platform`, `liem-tools`
- **Recommended visibility:** private
- **Priority and phase:** P2, phase 5
- **Status:** planned
- **Expected deliverables:** Manufacturing product module
- **Responsible discipline:** Product engineering (manufacturing engineering domain)
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-quality`

Inspection and quality intelligence.

- **Business purpose:** Apply LIEM to inspection planning and quality records.
- **Technical responsibilities:**
  - Inspection and quality workflows
  - Integration of dedicated machine-vision systems
- **Boundaries:**
  - Builds on liem-platform
  - Vision research stays in liem-vision
- **Planned dependencies:** `liem-platform`, `liem-vision`
- **Recommended visibility:** private
- **Priority and phase:** P3, phase 7
- **Status:** planned
- **Expected deliverables:** Quality product module
- **Responsible discipline:** Product engineering (quality engineering domain)
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-operations`

Industrial operations and maintenance.

- **Business purpose:** Apply LIEM to equipment operation and maintenance decisions.
- **Technical responsibilities:**
  - Operations and maintenance workflows
  - Sensor-informed assistance features
- **Boundaries:**
  - Builds on liem-platform
  - Time-series research stays in liem-temporal
- **Planned dependencies:** `liem-platform`, `liem-temporal`
- **Recommended visibility:** private
- **Priority and phase:** P3, phase 8
- **Status:** planned
- **Expected deliverables:** Operations product module
- **Responsible discipline:** Product engineering (industrial operations domain)
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-edge`

Local and private industrial AI deployment.

- **Business purpose:** Serve customers whose engineering data cannot leave their own network.
- **Technical responsibilities:**
  - On-premises and air-gapped deployment packaging
  - Optimised local inference runtimes
- **Boundaries:**
  - Does not train models
  - Shared deployment tooling lives in liem-infrastructure
- **Planned dependencies:** `liem-infrastructure`, `liem-core`, `liem-security`
- **Recommended visibility:** private
- **Priority and phase:** P2, phase 5
- **Status:** planned
- **Expected deliverables:** Private deployment package
- **Responsible discipline:** ML systems and deployment engineering
- **License decision:** proprietary-default; no license file; founder decision pending

## Division D: Developer and Research Ecosystem

### `liem-sdk`

Developer SDKs and API clients.

- **Business purpose:** Let customers and partners build on LIEM programmatically.
- **Technical responsibilities:**
  - Client libraries generated from or aligned with published API contracts
  - SDK versioning and compatibility
- **Boundaries:**
  - Contains no server logic or model code
  - API contracts are owned by liem-architecture
- **Planned dependencies:** `liem-architecture`
- **Recommended visibility:** private
- **Priority and phase:** P2, phase 5
- **Status:** planned
- **Expected deliverables:** Python and TypeScript clients
- **Responsible discipline:** Developer experience engineering
- **License decision:** undecided; candidate for future public release subject to founder and legal review

### `liem-bench`

Engineering model benchmarking.

- **Business purpose:** Measure whether LIEM systems are actually better for engineering work, under conditions that allow fair comparison with other models.
- **Technical responsibilities:**
  - Benchmark task definitions and scoring
  - Evaluation harness with provider-neutral model adapters
  - Result schemas, experiment metadata and reproducibility controls
- **Boundaries:**
  - Does not train models
  - Does not own dataset storage or licensing records (liem-data)
  - Never contains invented or illustrative scores presented as measurements
- **Planned dependencies:** `liem-architecture`, `liem-data`, `liem-tools`
- **Recommended visibility:** private
- **Priority and phase:** P0, phase 2
- **Status:** scaffolded
- **Expected deliverables:** Evaluation harness; Benchmark specifications; Measured result records
- **Responsible discipline:** ML evaluation engineering
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-research`

Research experiments and publications.

- **Business purpose:** Keep exploratory research reproducible and separate from product code.
- **Technical responsibilities:**
  - Experiment records and notebooks
  - Publication drafts and reproduction packages
- **Boundaries:**
  - Not a dependency of any product repository
  - Results are reported through liem-bench schemas
- **Planned dependencies:** `liem-bench`
- **Recommended visibility:** private
- **Priority and phase:** P2, phase 3
- **Status:** planned
- **Expected deliverables:** Experiment archive; Publication drafts
- **Responsible discipline:** Research
- **License decision:** undecided; publication and release terms require founder and legal review

### `liem-cookbook`

Developer tutorials and implementation examples.

- **Business purpose:** Shorten the time it takes developers to get value from LIEM APIs.
- **Technical responsibilities:**
  - Runnable tutorials and examples that use the SDK
- **Boundaries:**
  - Contains no proprietary model or platform code
  - Examples must run against released APIs only
- **Planned dependencies:** `liem-sdk`
- **Recommended visibility:** private
- **Priority and phase:** P3, phase 6
- **Status:** planned
- **Expected deliverables:** Tutorial collection
- **Responsible discipline:** Developer relations
- **License decision:** undecided; candidate for future public release subject to founder and legal review

## Division E: Company and Infrastructure

### `.github`

Organization profile and shared standards.

- **Business purpose:** Present LIEM AI publicly and give every repository the same contribution, security and engineering baseline.
- **Technical responsibilities:**
  - Organization profile README
  - Default community health files, issue and pull request templates
  - Workflow templates, development standards, repository registry and workspace scripts
- **Boundaries:**
  - Public: must never contain confidential strategy, proprietary architecture or customer information
  - Contains no product, model or research code
- **Planned dependencies:** none
- **Recommended visibility:** public
- **Priority and phase:** P0, phase 0
- **Status:** active
- **Expected deliverables:** Organization profile; Shared standards and templates; Registry, bootstrap and validation scripts
- **Responsible discipline:** Engineering operations
- **License decision:** no license file (all rights reserved by default); founder decision pending

### `liem-company`

Confidential business and product strategy.

- **Business purpose:** Hold the company's strategy, product, operations, finance, legal and planning documents in one controlled place.
- **Technical responsibilities:**
  - Strategy, product, operations, finance, legal and planning documentation
  - Decision log and risk register
- **Boundaries:**
  - Contains no source code
  - Never public; access limited to people who need it
- **Planned dependencies:** none
- **Recommended visibility:** private
- **Priority and phase:** P0, phase 0
- **Status:** scaffolded
- **Expected deliverables:** Company strategy documents; Master roadmap; Risk register
- **Responsible discipline:** Founder and business leadership
- **License decision:** proprietary and confidential; never licensed for public use

### `liem-architecture`

Master technical architecture.

- **Business purpose:** Keep one technical source of truth so independently built components fit together.
- **Technical responsibilities:**
  - Architecture documents and architecture decision records
  - Interface specifications and machine-readable contracts
  - Component registry and dependency graph
- **Boundaries:**
  - Contains specifications and contracts, not implementations
  - Business strategy stays in liem-company
- **Planned dependencies:** none
- **Recommended visibility:** private
- **Priority and phase:** P0, phase 1
- **Status:** scaffolded
- **Expected deliverables:** Master architecture; Interface specifications; Contracts and ADRs
- **Responsible discipline:** System architecture
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-infrastructure`

Deployment, compute and CI/CD infrastructure.

- **Business purpose:** Provide repeatable environments for training, evaluation and deployment without ad hoc setup.
- **Technical responsibilities:**
  - Infrastructure as code
  - Compute environments for training and serving
  - Shared CI/CD building blocks
- **Boundaries:**
  - Contains no application logic
  - Provisions nothing without explicit approval of cost
- **Planned dependencies:** `liem-architecture`, `liem-security`
- **Recommended visibility:** private
- **Priority and phase:** P1, phase 2
- **Status:** planned
- **Expected deliverables:** Environment definitions; Deployment pipelines
- **Responsible discipline:** Infrastructure and platform engineering
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-security`

Security architecture and enterprise governance.

- **Business purpose:** Meet the security expectations of enterprise engineering customers and protect their intellectual property.
- **Technical responsibilities:**
  - Security policies, controls and threat models
  - Shared security tooling and compliance evidence
- **Boundaries:**
  - Defines policy; enforcement is implemented in the owning repositories
  - Makes no certification claims that have not been achieved
- **Planned dependencies:** `liem-architecture`
- **Recommended visibility:** private
- **Priority and phase:** P1, phase 1
- **Status:** planned
- **Expected deliverables:** Security policy set; Threat models
- **Responsible discipline:** Security engineering
- **License decision:** proprietary-default; no license file; founder decision pending

### `liem-website`

Official company website.

- **Business purpose:** Give customers, researchers and candidates an accurate public account of LIEM AI.
- **Technical responsibilities:**
  - Public website source and content
- **Boundaries:**
  - Contains no product code or confidential content
  - Publishes only verified claims
- **Planned dependencies:** none
- **Recommended visibility:** private
- **Priority and phase:** P2, phase 4
- **Status:** planned
- **Expected deliverables:** Company website
- **Responsible discipline:** Web engineering and communications
- **License decision:** proprietary-default; no license file; founder decision pending
