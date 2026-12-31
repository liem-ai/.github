<div align="center">

<img src="assets/liem-logo.png" alt="LIEM AI logo" width="144" height="144">

# LIEM AI

**Large Intelligence Engineering Model**

### Intelligence. Engineered.

The intelligence layer for the physical world.

<sub>RESEARCH AND DEVELOPMENT &nbsp;·&nbsp; NO RELEASED MODELS OR PRODUCTS</sub>

</div>

---

## Why LIEM AI

Engineering runs on exact geometry, physical units, standards, tolerances,
and evidence. General-purpose AI models were not built for that.

LIEM AI is a research and engineering initiative developing multimodal
foundation models and intelligent systems for engineering, design,
manufacturing, and industrial operations: systems designed to work with
drawings, CAD geometry, calculations, and technical knowledge, and to show
the evidence behind every conclusion.

<table>
<tr>
<td width="50%" valign="top">

### Mission

To empower engineers, designers, manufacturers, and industrial organizations
with reliable AI systems that understand engineering intent, technical
knowledge, geometry, physics, manufacturing processes, and real-world
constraints.

</td>
<td width="50%" valign="top">

### Vision

A unified multimodal engineering intelligence that works alongside engineers
across the whole lifecycle: research, conceptual design, CAD modeling,
simulation, manufacturing, quality assurance, maintenance, and industrial
operations.

</td>
</tr>
</table>

## How we think about the problem

Language models are good at reading and explaining. They are not a reliable
source of numbers. Our approach keeps those roles separate: models interpret
and reason, deterministic tools calculate, and a verification step checks the
result before a person approves it.

```mermaid
flowchart LR
    A["Engineering inputs<br/>documents, drawings, CAD, data"] --> B["Understanding<br/>multimodal models"]
    B --> C["Reasoning<br/>with company knowledge"]
    C --> D["Deterministic tools<br/>unit-aware calculation"]
    D --> E["Verification<br/>evidence and uncertainty"]
    E --> F["Engineer<br/>review and approval"]
```

<sub>Conceptual overview of the intended approach. It describes a design
direction, not a released system.</sub>

## Research areas

| Area | Focus |
|:--|:--|
| **Engineering language models** | Reasoning over technical knowledge, standards, and requirements |
| **Vision-language intelligence** | Technical drawings, diagrams, and industrial imagery |
| **Geometry and 3D understanding** | CAD models, B-rep, meshes, and point clouds |
| **Physics-informed machine learning** | Simulation data and learned surrogates |
| **Industrial time series** | Sensor and equipment data |
| **Multimodal representation** | Shared representations across engineering data types |
| **Reasoning and verification** | Deterministic checks, uncertainty, and evidence traceability |
| **Agentic engineering systems** | Multi-step workflows with human approval |
| **Industrial knowledge** | Retrieval over company-specific engineering knowledge |
| **Enterprise and private deployment** | Integration with engineering systems; local and edge operation |

## Planned ecosystem

Everything below is planned or in early development.

| Division | Scope |
|:--|:--|
| **Foundation model research** | Language, vision, geometry, physics, time-series, and embedding models for engineering |
| **Intelligence infrastructure** | Agent workflows, knowledge retrieval, verification, enterprise connectors, deterministic engineering tools, and data governance |
| **Products** | A unified engineering workspace, followed by capabilities for design, manufacturing, quality, operations, and private deployment |
| **Developer and research ecosystem** | SDKs, benchmarks, research publications, and tutorials |
| **Company and infrastructure** | Architecture, security, and deployment foundations |

## Engineering principles

- **Accuracy and reliability.** Numerical results come from deterministic,
  unit-aware calculation, not from a model's arithmetic.
- **Evidence-grounded intelligence.** Findings cite the documents, geometry,
  and calculations they rest on.
- **Human-centered engineering.** Consequential decisions stay with qualified
  people; the system supports their judgment.
- **Enterprise security and privacy.** Customer engineering data will be
  isolated and never used to train general models without explicit
  authorization.
- **Interoperability.** Systems are built around documented interfaces and
  existing engineering formats.
- **Responsible industrial automation.** Capabilities are stated with their
  limitations and their range of validity.
- **Reproducible research.** Experiments record their data, configuration,
  and code versions, and we report only results we have measured.

## Roadmap

A direction, not a schedule. No dates are implied.

| Phase | Focus | Status |
|:--|:--|:--|
| 0 | Organization foundation: standards, governance, repository ecosystem | Complete |
| 1 | Master architecture and shared interfaces | In progress |
| 2 | Foundation model baselines, data pipelines, and benchmarks | In progress |
| 3 | Engineering intelligence: geometry, calculation, knowledge, verification | In progress |
| 4 | Integrated prototype | Early internal prototype |
| 5 | Enterprise integration and private deployment | Planned |
| 6 | Commercial validation | Planned |
| 7 | Proprietary model expansion | Planned |
| 8 | Company expansion | Planned |

## Development status

*Updated December 2026.*

LIEM AI is developing its architecture, data pipelines, evaluation
methodology, and deterministic engineering tools. An early internal prototype
tries out the approach described above. It works on small engineering tasks
through real tools: checking circuit schematics, making simple parts and
assemblies, calculating with units, testing control logic, and running basic
motion and strength simulations. It asks a person before it changes a file
and records every step in a report. It can still make mistakes, and its
results have not been reviewed by qualified engineers.

The prototype runs on an existing open-weight model made by others. We have
begun first internal experiments in training such a model further for
engineering work. LIEM AI has not built a foundation model of its own. There
are no released models, products, or benchmark results. We publish capability
claims only after they have been measured under documented, reproducible
conditions.

Most LIEM AI repositories are private while this work is under way. The
shared standards for the organization are public in the
[`.github`](https://github.com/liem-ai/.github) repository.

---

<div align="center">

**LIEM AI**

Intelligence. Engineered.

</div>
