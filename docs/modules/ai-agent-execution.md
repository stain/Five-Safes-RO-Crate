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
| `subjectOf` | SHOULD identify the agent's Agent Resource Package, where one exists | A referenced RO-Crate (see: [Agent Resource Packages](#agent-resource-packages)). |

The agent is the person's or organisation's tool. It MUST NOT be the `agent` of a process, because the core requires the `agent` to be a `Person` or `Organization` (see: [Who Performed a Process](../index.md#who-performed-a-process)).

```json
{
  "@id": "urn:eosc-aissistant:ra:exploratory-research",
  "@type": ["SoftwareApplication", "ai:AISystem"],
  "name": "Exploratory Research Agent",
  "version": "0.1.0-baseline",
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

The [example ARP](ai-agent-execution/example/ro-crate-metadata.json) ([preview](ai-agent-execution/example/ro-crate-preview.html)) packages the EOSC AIssistant Exploratory Research Agent, with placeholder files where the draft has none. Each file that follows a published format names the exact version of that format with `conformsTo`, described as an entity of its own, so a consumer knows what kind of JSON or YAML it holds:

| File | `conformsTo` |
|---|---|
| Workflow definition, model configuration | [Open Agent Specification 26.1.0](https://oracle.github.io/agent-spec/26.1.0/); the workflow also [Bioschemas ComputationalWorkflow 1.0](https://bioschemas.org/profiles/ComputationalWorkflow/1.0-RELEASE) |
| A2A Agent Card | [A2A 0.2.6](https://a2a-protocol.org/v0.2.6/specification/) |
| MCP connector descriptions | [MCP server.json schema 2025-12-11](https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json) |
| Croissant descriptions | [Croissant 1.0](http://mlcommons.org/croissant/1.0) |
| Few-shot and benchmark data | [JSON Lines](https://jsonlines.org/) |
| AI4OS deployment metadata | [AI4OS application metadata schema 2.3.0](https://docs.ai4os.eu/projects/ai4-metadata/latest/_static/schemata/ai4-apps-v2.3.0.json) |
| State schema | [JSON Schema 2020-12](https://json-schema.org/draft/2020-12/schema) |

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
    {"@id": "urn:eosc-aissistant:ra:exploratory-research"},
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

```json
{
  "@id": "https://tre72.example.org/services/core-mcp",
  "@type": "SoftwareApplication",
  "name": "CORE MCP server, as deployed in TRE72",
  "version": "0.1.0",
  "codeRepository": "https://github.com/oacore/core-mcp",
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

!!! warning
    A prefix that is not bound does not raise a JSON-LD error. Without the `ai` binding, `ai:AISystem` is read as an IRI whose scheme is `ai`, so the type silently loses its meaning.
