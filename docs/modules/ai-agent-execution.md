# Module: AI Agent Execution

A module of the [Five Safes RO-Crate profile](../index.md). It is declared alongside the core profile in an RO-Crate's `conformsTo`, as described in [Conformance and Modules](../index.md#conformance-and-modules).

* Permalink: <https://w3id.org/5s-crate/1.0-DRAFT/modules/ai-agent-execution>
* Profile of: <https://w3id.org/5s-crate/1.0-DRAFT>, identified with `isProfileOf` on the module's Profile entity
* Version: 1.0-DRAFT
* Status: Working Draft
* Published: 2027-XX-XX
* Comments and suggestions: <https://github.com/eScienceLab/Five-Safes-RO-Crate/issues>

_The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14 [[RFC2119](https://doi.org/10.17487/RFC2119)] [[RFC8174](https://doi.org/10.17487/RFC8174)] when, and only when, they appear in all capitals, as shown here._

## Scope

An AI agent is software that uses one or more models, usually a language model, to plan and carry out steps of a task, calling tools and services as it goes. Inside a TRE an agent may screen literature, write and run analysis code, or draft outputs for checking. Its work raises questions that a TRE has to answer for any process, and some that are particular to agents:

| Question | Recorded with |
|---|---|
| Which agent, in which exact version? | The agent, an asset with its own IRI, as the run's `instrument`, and the [Agent Resource Package](#agent-resource-packages) that describes it (see: [The Agent](#the-agent)). |
| Which models did it call? | Each model version, as the run's `instrument` (see: [Models](#models)). |
| Who is responsible for the run? | The person or organisation that operated the agent, as `agent`, as for any automated step in the core (see: [Agent Runs](#agent-runs)). |
| Where did data go? | Each tool or model service the run called, with the organisation that operates it (see: [Tools and Services](#tools-and-services)). |
| Which of its proposals did a person confirm? | Checks and decisions by people, as in the core (see: [Human Review](#human-review)). |

To conform to this module, an RO-Crate that already conforms to the core needs three additions: the module, declared in the Root Data Entity's `conformsTo` with its Profile entity; the module term `#AgentRun` in the `additionalType` of each [agent run](#agent-runs); and `ai:AISystem` in the `@type` of each agent those runs use.

The module leaves out:

- the description of the agent as a reusable package: its methodology, workflow definition, prompts, tool descriptions and benchmarks. These belong in the agent's [Agent Resource Package](#agent-resource-packages), which this module references;
- training or fine-tuning a model, and checking a model before release, which are covered by [Trained Model Output Checking](trained-model-output-checking.md);
- checking what an agent produced before release, which follows the output checking modules for that kind of output, such as [Statistical Output Checking](statistical-output-checking.md);
- the full trace of a run, such as every prompt, response and tool call. A trace MAY be included as a report (see: [Traces and Egress](#traces-and-egress)), and its content is not described in the metadata.

## The Agent

The **agent** is the software that performed the run. Each version is an asset with its own absolute IRI, so that runs, checks and other RO-Crates can name exactly the version they concern.

| Property | Requirement | Description |
|---|---|---|
| `@id` | MUST be an absolute IRI | Identifies one exact agent version. |
| `@type` | MUST include `SoftwareApplication` and `ai:AISystem` | `SoftwareApplication` as the core describes software (see: [Kinds of Asset](../index.md#kinds-of-asset)); the DPV term marks it as an AI system. |
| `name`, `version` | SHOULD | As the core asks of a software asset (see: [Software and Models](../index.md#software-and-models)). |
| `publisher` | SHOULD | The `Organization` that maintains the agent. |
| `dct:isVersionOf` | SHOULD identify the agent across its versions | A version-less IRI, so that runs of different versions of the same agent can be found together, as for [standards](#selecting-by-standard). Its entity is typed `["CreativeWork", "ai:AISystem"]`, as it has no single version. |
| `subjectOf` | SHOULD identify the agent's Agent Resource Package, where one exists | A referenced RO-Crate (see: [Agent Resource Packages](#agent-resource-packages)). |

The agent is the person's or organisation's tool. It MUST NOT be the `agent` of a process, because the core requires the `agent` to be a `Person` or `Organization` (see: [Who Performed a Process](../index.md#who-performed-a-process)).

```json
{
  "@id": "https://w3id.org/eosc-aissistant/agents/exploratory-research/0.1.0-baseline",
  "@type": ["SoftwareApplication", "ai:AISystem"],
  "name": "Exploratory Research Agent",
  "version": "0.1.0-baseline",
  "dct:isVersionOf": {"@id": "https://w3id.org/eosc-aissistant/agents/exploratory-research"},
  "publisher": {"@id": "https://core.ac.uk/"},
  "subjectOf": {"@id": "https://w3id.org/eosc-aissistant/arp/exploratory-research/0.1.0-baseline"}
}
```

### Agent Resource Packages

An **Agent Resource Package** (ARP) is an RO-Crate that gathers the reusable resources of an agent: its methodology, workflow definition, A2A Agent Card, tool descriptions, development and benchmark data, model configuration and state schema. It follows its own profile, not this one, because it describes software rather than an activity in a TRE.

A Five Safes RO-Crate refers to an ARP as it refers to any other RO-Crate (see: [Referencing Another RO-Crate](../index.md#referencing-another-ro-crate)): a `Dataset` whose `@id` is the ARP's canonical identifier, reachable through `hasPart`. The ARP describes the agent with the same IRI as the activity record, which is how the two descriptions are joined.

```json
{
  "@id": "https://w3id.org/eosc-aissistant/arp/exploratory-research/0.1.0-baseline",
  "@type": "Dataset",
  "name": "Agent Resource Package: Exploratory Research Agent 0.1.0-baseline",
  "version": "0.1.0",
  "datePublished": "2026-12-03",
  "conformsTo": [
    {"@id": "https://w3id.org/ro/crate"},
    {"@id": "https://w3id.org/eosc-aissistant/arp-profile/0.1"}
  ]
}
```

A TRE can import an ARP before approving an agent for use, and the snapshot that records the approval then identifies the ARP version it approved.

The [example ARP](ai-agent-execution/example/ro-crate-metadata.json) (<a href="example/ro-crate-preview.html">preview</a>) packages the EOSC AIssistant Exploratory Research Agent, with placeholder files where the draft has none. It follows the recommendations below, which an ARP profile would formalise.

### Formats and Standards

An agent's resources are mostly JSON and YAML files, and the media type alone does not say what a file holds: an Agent Card, an MCP server description and a state schema are all `application/json`. A file whose content follows a published format or schema SHOULD therefore name it with `conformsTo`:

- `encodingFormat` gives the syntax, such as `application/json`; `conformsTo` gives the kind of document.
- The target is an entity of its own, a `CreativeWork` with `name` and `version`, whose `@id` identifies the exact version: the schema's `$id` for a format defined by a JSON Schema, otherwise a versioned specification URL or a DOI. A URL that always points to the latest version, such as `https://a2a-protocol.org/latest/specification/`, MUST NOT be used, as its meaning changes with each release.
- The versioned entity SHOULD identify the standard as a whole with `dct:isVersionOf`, a `CreativeWork` with a version-less `@id` (see: [Selecting by Standard](#selecting-by-standard)).
- The version MUST match the version the file declares, where it declares one, such as `agentspec_version` in an Agent Spec file or `$schema` in a JSON file.
- `Profile` is added to the `@type` only for an RO-Crate profile, such as the Bioschemas ComputationalWorkflow profile.

```json
[
  {
    "@id": "2_workflows_and_skills/agent_card.a2a.json",
    "@type": "File",
    "encodingFormat": "application/json",
    "conformsTo": {"@id": "https://a2a-protocol.org/v0.2.6/specification/"}
  },
  {
    "@id": "https://a2a-protocol.org/v0.2.6/specification/",
    "@type": "CreativeWork",
    "name": "Agent2Agent (A2A) Protocol Specification",
    "version": "0.2.6",
    "dct:isVersionOf": {"@id": "https://a2a-protocol.org/"}
  },
  {
    "@id": "https://a2a-protocol.org/",
    "@type": "CreativeWork",
    "name": "Agent2Agent (A2A) Protocol"
  }
]
```

| Standard | Applies to | Version-less entity | `conformsTo`, as in the example | How it is applied |
|---|---|---|---|---|
| Open Agent Specification | The workflow definition, and component files such as an LLM configuration | `{"@id": "https://oracle.github.io/agent-spec/"}` | `{"@id": "https://oracle.github.io/agent-spec/26.1.0/"}` | The workflow file is typed `["File", "SoftwareSourceCode", "ComputationalWorkflow"]`, with the same entity as `programmingLanguage` (typed `ComputerLanguage` as well), and also conforms to Bioschemas ComputationalWorkflow (`https://bioschemas.org/profiles/ComputationalWorkflow`, version `https://bioschemas.org/profiles/ComputationalWorkflow/1.0-RELEASE`). An LLM configuration names a model by the provider's label; the exact model is described separately (see: [Models](#models)). |
| A2A | The Agent Card | `{"@id": "https://a2a-protocol.org/"}` | `{"@id": "https://a2a-protocol.org/v0.2.6/specification/"}` | The card is `about` the agent. A card holding a service `url` describes one deployment, so an ARP that is deployed by several organisations holds a template card, and each deployment publishes its own at `/.well-known/agent-card.json`. |
| Model Context Protocol | The MCP servers the agent calls | `{"@id": "https://modelcontextprotocol.io/specification"}` | `{"@id": "https://modelcontextprotocol.io/specification/2025-11-25"}` | A server is a `SoftwareApplication` with `url`, `version` and, where known, `codeRepository`, which conforms to the dated protocol revision it implements. |
| MCP `server.json` | Tool connector descriptions | `{"@id": "https://github.com/modelcontextprotocol/registry"}` | `{"@id": "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json"}` | The description is `about` the server. A client configuration with an `mcpServers` object has no published format, so it carries no `conformsTo`. |
| OpenAPI | A tool exposed as an HTTP API | `{"@id": "https://spec.openapis.org/oas/"}` | The version in the document's `openapi` field, such as `{"@id": "https://spec.openapis.org/oas/v3.1.1.html"}` | The OpenAPI document is `about` the API, as for an MCP description. |
| Croissant | Descriptions of development, training and evaluation data | `{"@id": "http://mlcommons.org/croissant/"}`, the namespace Croissant keeps stable across versions | `{"@id": "http://mlcommons.org/croissant/1.0"}` | The Croissant file is `about` the data, and the data is `subjectOf` the Croissant file. Croissant describes the records and fields; the ARP places the data among the agent's resources and records its role (see: [Components](#components)). |
| JSON Lines | Example, few-shot and benchmark records | `{"@id": "https://jsonlines.org/"}` | None: JSON Lines has no versions, so files conform to the version-less `@id` | `encodingFormat` is `application/jsonl`, which is not yet registered. |
| JSON Schema | A schema, such as the agent's state schema | `{"@id": "https://json-schema.org/specification"}` | The meta-schema in the schema's `$schema`, such as `{"@id": "https://json-schema.org/draft/2020-12/schema"}` | A document written to follow a schema conforms to the schema's own `$id`: a state export produced by a run of the agent `conformsTo` the ARP's state schema, which is how a consumer knows how to read it. |
| AI4OS metadata | Deployment metadata for the AI4EOSC platform | `{"@id": "https://github.com/ai4os/ai4-metadata"}` | `{"@id": "https://docs.ai4os.eu/projects/ai4-metadata/latest/_static/schemata/ai4-apps-v2.3.0.json"}` | The file is `about` the agent and records its `metadata_version`. |
| Agent Skills | A skill folder with a `SKILL.md` | `{"@id": "https://agentskills.io/specification"}` | None yet: the specification has no versions | The skill folder is a `Dataset` with its own `version`. |
| Protocols and checklists, such as PRISMA 2020 | A methodological guideline the agent follows | Not applicable | None: a guideline is not a file format | The packaged file `encodesCreativeWork` the guideline, identified by its DOI, such as `https://doi.org/10.1136/bmj.n71`, and typed `["CreativeWork", "HowTo"]` with its `version`, as the core describes [packaged copies](../index.md#packaged-copies-of-identified-assets). |

#### Selecting by Standard

A consumer often asks which files are Agent Cards, whatever their A2A version, and a profile often says which standards it accepts, while each file must still record the exact version it follows. There are several ways to give a standard a version-less identifier as well:

| Approach | Strengths | Weaknesses |
|---|---|---|
| `conformsTo` both the versioned and the version-less `@id` | Selected without following a link. | Two values that say different things: a reader cannot tell which version the file follows without comparing them, and RO-Crate recommends a single `conformsTo` where the version matters, as on the metadata descriptor. |
| `conformsTo` the version-less `@id`, with the version in another property of the file | One value to select by. | No standard property says which version of a standard a file follows: `version` is the file's own version. |
| A pattern on the versioned IRI, such as `^https://a2a-protocol.org/v[0-9.]+/specification/$` | Needs no extra entities. | Each standard needs its own pattern, which breaks when the publisher changes its URLs. |
| Version-less identifiers minted by the ARP profile, such as `https://w3id.org/eosc-aissistant/arp-profile/terms/A2A` | Under the profile's control. | Duplicates identifiers the publishers already have, and needs keeping in step with them. |
| `conformsTo` the versioned `@id`, whose entity identifies the version-less one with `dct:isVersionOf` | The file states one exact version, and the standard is one link away. The same property links an activity record and its snapshots in the core (see: [Record and RO-Crate Identifiers](../index.md#record-and-ro-crate-identifiers)). | A query follows two links, such as the SPARQL path `dct:conformsTo/dct:isVersionOf`. |

The last approach is recommended. The version-less `@id` is the publisher's own: the standard's home page or repository where it has no version-less specification URL. A standard without versions, such as JSON Lines, is the target of `conformsTo` directly. The ARP profile, when it is published as a Profile Crate, can list the version-less entities of the standards it accepts, and the versions it recommends, in the same way.

A model the agent uses is described as in [Models](#models). Where the ARP holds a model card or describes a model fine-tuned for the agent, the [FAIR4ML](https://w3id.org/fair4ml) 0.1.0 properties `fair4ml:fineTunedFrom`, `fair4ml:trainedOn`, `fair4ml:validatedOn` and `fair4ml:testedOn` MAY record its base model and the role of each dataset.

### Components

The draft ARPs give each kind of resource a numbered folder, such as `1_methodology/` and `5_evaluation_benchmarks/`, so that the folder's name says what its files are for. That has several drawbacks:

- the meaning is in a name, which no metadata records and which drafts already spell differently (`6_provenance_and_reproducibility` and `7_provenance_and_reproducibility`);
- one folder can hold several kinds of resource, such as workflows and skills, or models and software, and a resource can serve more than one purpose;
- a resource held outside the package, such as a model on Hugging Face or an MCP server in its own repository, has no folder;
- a rule such as "the folder needs to exist but can be empty" checks a directory, not the resources in it.

There are four ways to record the kind of a resource in the metadata instead:

| Approach | Strengths | Weaknesses |
|---|---|---|
| A new `@type` for each kind, such as `arp:Methodology` | Selects entities by type. | Each type needs a context entry or a full IRI. Tools that know only schema.org ignore it. A kind of resource is a role, which `@type` is not meant for. |
| A term in `additionalType`, such as `https://w3id.org/eosc-aissistant/arp-profile/terms/Methodology` | Needs no context change. Works on a directory, a file and an external resource alike, and allows several values. The same approach is used by the modules of this profile to select checks, and MASP rules and SHACL shapes can test for it. | The terms have to be defined and published, for example in the ARP's Profile Crate. |
| Inferring the kind from `conformsTo` and `encodingFormat` | Needs nothing new. | Works only where a standard is specific to one kind, such as an Agent Card. Development and test data are both JSON Lines with a Croissant description. |
| A nested RO-Crate for each component | Lets a large or shared resource, such as a corpus or a benchmark, be versioned and cited on its own. | Too heavy as the default for a few files. |

The recommended approach is `additionalType`, with terms at two levels:

- **component terms**, one for each kind of folder, on the `Dataset` of that folder, or on a single resource outside any folder;
- **resource terms**, on each file or external resource, for what it is within its component, such as an Agent Card or a prompt.

The component terms are the component names the draft ARP manifest already uses, such as `models_and_software` for the `6_*` folder, so a manifest written that way converts to the RO-Crate one to one. Each covers one or more of the components of the ARP's conceptual definition.

Folder names then carry no meaning: the numbered folders can stay as a convention for people, and a requirement such as "an ARP has an agent definition" becomes "the Root Data Entity reaches, through `hasPart`, an entity whose `additionalType` includes `arp:AgentDefinition`". The terms form a version-less `DefinedTermSet`, `https://w3id.org/eosc-aissistant/arp-profile/terms/`, so that a term keeps its IRI across versions of the ARP profile; the prefix `arp:` stands for that namespace. They are listed under [Agent Resource Package Terms](#agent-resource-package-terms), and will also be listed in the ARP's Profile Crate. An ARP MAY describe the terms it uses as `DefinedTerm` entities with `inDefinedTermSet`, so that its preview shows their names.

| Component term | Manifest key | Folder in the example | Conceptual components | Resource terms |
|---|---|---|---|---|
| `arp:Methodology` | `methodology` | `1_methodology/` | Methodology and protocol | `arp:Protocol`, `arp:Criteria`, `arp:Template` |
| `arp:WorkflowsAndSkills` | `workflows_and_skills` | `2_workflows_and_skills/` | Workflow and orchestration; Skills | `arp:AgentDefinition`, `arp:AgentCard`, `arp:Prompt` |
| `arp:ToolsAndInterfaces` | `tools_and_interfaces` | `3_data_and_infrastructure/` | Tools and interfaces | `arp:ToolInterface` |
| `arp:TrainingAndDev` | `training_and_dev` | `4_training_and_dev/` | Primary and training data | `arp:DevelopmentData` |
| `arp:EvaluationBenchmarks` | `evaluation_benchmarks` | `5_evaluation_benchmarks/` | Benchmarks and evaluation resources | `arp:Benchmark`, `arp:BenchmarkData`, `arp:EvaluationScript` |
| `arp:ModelsAndSoftware` | `models_and_software` | `6_models_and_software/` | Models and controller; Software and configuration | `arp:ModelConfiguration`, `arp:DeploymentDescriptor` |
| `arp:Provenance` | `provenance` | `7_provenance_and_reproducibility/` | State and audit | `arp:StateSchema`, `arp:AuditPolicy` |

The `3_data_and_infrastructure/` folder shows why the term is needed: its name suggests data, but it holds the tool descriptions.

In the example, each folder, including `2_workflows_and_skills/prompts/`, is reachable from the Root Data Entity through `hasPart`, and is a `Dataset` with its component terms, each file has a resource term, and the external model and MCP server carry the component term of the component they belong to, as they have no folder. The example describes each term it uses as a `DefinedTerm`. The development and test splits are also marked with the DPV terms `ai:ValidationData` and `ai:TestingData`.

A few resources need no resource term, because their `conformsTo` already says what they are: the Croissant descriptions, and the agent itself, which is the Root Data Entity's `mainEntity`.

```json
{
  "@id": "2_workflows_and_skills/",
  "@type": "Dataset",
  "name": "Workflow and skills",
  "additionalType": [
    {"@id": "https://w3id.org/eosc-aissistant/arp-profile/terms/WorkflowsAndSkills"}
  ],
  "hasPart": [
    {"@id": "2_workflows_and_skills/workflow_graph.agentspec.yaml"},
    {"@id": "2_workflows_and_skills/agent_card.a2a.json"},
    {"@id": "2_workflows_and_skills/prompts/"}
  ]
}
```

## Models

A model that an agent calls is an asset of its own. Where it was trained in the TRE, it follows [The Model](trained-model-output-checking.md#the-model) in Trained Model Output Checking. A model from elsewhere is a contextual entity:

| Property | Requirement | Description |
|---|---|---|
| `@id` | MUST be an absolute IRI | Identifies one exact model version, such as a dated snapshot of a hosted model or a pinned revision of a model repository. A name that the provider can point to a different model later, such as `gpt-4o`, does not identify a version. |
| `@type` | MUST include `ai:TrainedModel`, or a narrower DPV term such as `ai:LLM` or `ai:FineTunedModel` | As in Trained Model Output Checking. |
| `name`, `version` | SHOULD | `version` is the provider's own label for the exact version, as text. |
| `publisher` | SHOULD | The `Organization` that provides the model. |

An agent that uses a fine-tuned adapter on a base model names both: the adapter as one model, which identifies the base model with `prov:wasDerivedFrom`.

```json
{
  "@id": "https://huggingface.co/example-org/screening-llm/tree/3f2a9c1e",
  "@type": ["Dataset", "ai:LLM"],
  "name": "Screening language model",
  "version": "3f2a9c1e",
  "publisher": {"@id": "https://example.org/model-provider"}
}
```

## Agent Runs

An **agent run** is a process whose `additionalType` includes `https://w3id.org/5s-crate/1.0-DRAFT/modules/ai-agent-execution#AgentRun`. That value is how the module selects the processes it applies to. A working record or snapshot that declares this module MUST record at least one agent run under the Root Data Entity's `mentions`.

| Property | Requirement | Description |
|---|---|---|
| `@type` | MUST include one of the core's [Kinds of Process](../index.md#kinds-of-process) and `prov:Activity` | Normally `CreateAction`, as a run produces an asset. The core's [Process Shape](../index.md#process-shape) then applies. |
| `additionalType` | MUST include the module term | |
| `agent` | MUST | The person or organisation that started or operated the run, as for any automated step in the core: "Where an automated step is attributed to an operating organisation, `agent` identifies the organisation and the `instrument` (the software)" (see: [Who Performed a Process](../index.md#who-performed-a-process)). |
| `instrument` | MUST include the agent version; <br><br> SHOULD include each model version it called, each tool or service it called, and the exact version of its configuration | Configuration includes the workflow definition, prompts and model settings, as a versioned `CreativeWork`, which MAY be described in the ARP. |
| `object` | SHOULD identify the data and instructions the run started from | For example a research question, or the exact version of a dataset. |
| `result` | SHOULD identify each asset the run produced, once `actionStatus` is `CompletedActionStatus`; <br><br> MAY identify a [trace](#traces-and-egress) | |
| `prov:wasInformedBy` | MAY identify earlier runs, checks or requests the run continued from | For example a run resumed from the saved state of an earlier one. |

```json
{
  "@id": "https://tre72.example.org/activities/A123/runs/agent-1",
  "@type": ["CreateAction", "prov:Activity"],
  "additionalType": {"@id": "https://w3id.org/5s-crate/1.0-DRAFT/modules/ai-agent-execution#AgentRun"},
  "name": "Literature survey by the Exploratory Research Agent",
  "agent": {"@id": "https://orcid.org/0000-0002-1825-0097"},
  "provider": {"@id": "https://ror.org/027m9bs27"},
  "object": {"@id": "https://tre72.example.org/activities/A123/assets/research-question/v1"},
  "instrument": [
    {"@id": "https://w3id.org/eosc-aissistant/agents/exploratory-research/0.1.0-baseline"},
    {"@id": "https://huggingface.co/example-org/screening-llm/tree/3f2a9c1e"},
    {"@id": "https://tre72.example.org/services/core-mcp"}
  ],
  "result": [
    {"@id": "https://tre72.example.org/activities/A123/assets/synthesis/v1"},
    {"@id": "runs/agent-1/trace.jsonl"}
  ],
  "startTime": "2027-04-02T09:00:00Z",
  "endTime": "2027-04-02T09:40:00Z",
  "actionStatus": {"@id": "http://schema.org/CompletedActionStatus"}
}
```

## Tools and Services

An agent's tool calls and model calls can send data out of the environment the run took place in. Each tool or model service that a run called SHOULD be described as a `SoftwareApplication` with an absolute IRI and a `provider` identifying the `Organization` that operates it, so that a checker can see which organisations received data. A service run inside the TRE has the TRE, or one of [its nodes](../index.md#the-tre-and-its-nodes), as `provider`.

| Property | Requirement | Description |
|---|---|---|
| `@id` | MUST be an absolute IRI | The service as the run used it, such as an MCP server's endpoint. |
| `@type` | MUST include `SoftwareApplication` | |
| `provider` | SHOULD | The operating `Organization`. |
| `codeRepository`, `version` | MAY | The software the service runs. |

A service that implements a published protocol names the exact version with `conformsTo`, as in [Formats and Standards](#formats-and-standards): an MCP server the dated MCP revision, an HTTP API the version of its OpenAPI description. Where a run calls another agent over A2A, that agent's work is an agent run of its own, with the organisation that operates it as `provider` and `prov:wasInformedBy` the calling run; the receiving organisation records it in its own RO-Crate where the two are separate parties (see: [Node Provenance RO-Crates](../index.md#node-provenance-ro-crates)).

```json
{
  "@id": "https://tre72.example.org/services/core-mcp",
  "@type": "SoftwareApplication",
  "name": "CORE MCP server, as deployed in TRE72",
  "version": "0.1.0",
  "codeRepository": "https://github.com/oacore/core-mcp",
  "conformsTo": {"@id": "https://modelcontextprotocol.io/specification/2025-11-25"},
  "provider": {"@id": "https://ror.org/027m9bs27"}
}
```

## Human Review

An agent may pause for a person to confirm its proposals, such as an uncertain decision to include a paper. Each such review is a process of the core: an `AssessAction` where the person examined the agent's proposals, with the person as `agent`, the run's results under review as `object`, and the run under `prov:wasInformedBy`. Where the person's answer permits or refuses something, it is an `AuthorizeAction` or `RejectAction` (see: [Release Decisions and Requests](../index.md#release-decisions-and-requests)). A review that took place during the run MAY be listed with the run under one overall `Action`, linked with `dct:hasPart`.

## Traces and Egress

A trace of a run, such as its prompts, responses and tool calls, MAY be included as a `File` under the run's `result`. A trace can hold extracts of the data the agent read, so it is checked like any other output before it leaves the TRE. An [egress snapshot](../index.md#ro-crates-and-egress) MAY leave out traces, provided the retained entities and references still satisfy the core and this module.

## Terms and Context

The module defines one term of its own, under the namespace `https://w3id.org/5s-crate/1.0-DRAFT/modules/ai-agent-execution#`:

| Term | Where it is used | Meaning |
|---|---|---|
| `#AgentRun` | A value of `additionalType` on a process | A process in which an AI agent performed some or all of the work on behalf of the process's `agent`. |

All other terms are published elsewhere:

| Vocabulary | Namespace (prefix) | Used here for |
|---|---|---|
| [Data Privacy Vocabulary](https://w3id.org/dpv) 2.3, [AI](https://w3id.org/dpv/ai) extension | `https://w3id.org/dpv/ai#` (`ai:`) | `AISystem`, `TrainedModel`, `FineTunedModel`, `LLM`. |

The RO-Crate context binds `dct`; this module also needs the `ai` prefix:

```json
{
  "@context": [
    "https://w3id.org/ro/crate/1.3/context",
    {"ai": "https://w3id.org/dpv/ai#"}
  ]
}
```

### Agent Resource Package Terms

The [Agent Resource Packages](#agent-resource-packages) an agent run refers to use the following terms in `additionalType`. They belong to the ARP profile, not to this module, and are listed here until that profile is published. They form the version-less `DefinedTermSet` `https://w3id.org/eosc-aissistant/arp-profile/terms/`, and each term's IRI is that namespace followed by its name, such as `https://w3id.org/eosc-aissistant/arp-profile/terms/AgentCard`.

| Term | Used on | Meaning |
|---|---|---|
| `arp:Methodology` | A component: on the `Dataset` of a folder, or on a resource outside any folder | Scientific rules, protocols and quality constraints the agent follows. |
| `arp:WorkflowsAndSkills` | A component: on the `Dataset` of a folder, or on a resource outside any folder | How the agent's stages are coordinated, and its reusable capabilities, such as prompts and templates. |
| `arp:ToolsAndInterfaces` | A component: on the `Dataset` of a folder, or on a resource outside any folder | Systems and functions available to the agent, such as APIs and MCP servers. |
| `arp:TrainingAndDev` | A component: on the `Dataset` of a folder, or on a resource outside any folder | Data used to train, fine-tune or develop the agent, such as few-shot examples. |
| `arp:EvaluationBenchmarks` | A component: on the `Dataset` of a folder, or on a resource outside any folder | Benchmarks and evaluation resources: evaluation data, reference answers, metrics and scoring code. |
| `arp:ModelsAndSoftware` | A component: on the `Dataset` of a folder, or on a resource outside any folder | Models the agent calls and their configuration, and the agent's software and deployment configuration. |
| `arp:Provenance` | A component: on the `Dataset` of a folder, or on a resource outside any folder | Schemas for the agent's state and outputs, and policies for audit and reproducibility. |
| `arp:Protocol` | A resource | A methodological protocol or reporting guideline the agent follows. |
| `arp:Criteria` | A resource | Rules the agent applies to accept or reject candidates. |
| `arp:Template` | A resource | A template filled in for each use of the agent. |
| `arp:AgentDefinition` | A resource | The declarative definition of the agent's workflow, models and tools. |
| `arp:AgentCard` | A resource | How other agents discover and call this agent. |
| `arp:Prompt` | A resource | Instructions given to a model at one step of the workflow. |
| `arp:ToolInterface` | A resource | A description of a tool or service the agent can call. |
| `arp:DevelopmentData` | A resource | Examples used while developing the agent, such as few-shot examples. |
| `arp:Benchmark` | A resource | A task with evaluation data, reference answers and a scoring method. |
| `arp:BenchmarkData` | A resource | Held-out evaluation records with reference answers. |
| `arp:EvaluationScript` | A resource | Code that runs the agent on a benchmark and scores it. |
| `arp:ModelConfiguration` | A resource | Settings for calling a model, such as its endpoint and parameters. |
| `arp:DeploymentDescriptor` | A resource | Metadata needed to deploy the agent on a platform. |
| `arp:StateSchema` | A resource | A schema for the agent's reusable state and outputs. |
| `arp:AuditPolicy` | A resource | Which events of a run are logged for audit. |

!!! warning
    A prefix that is not bound does not raise a JSON-LD error. Without the `ai` binding, `ai:AISystem` is read as an IRI whose scheme is `ai`, so the type silently loses its meaning.
