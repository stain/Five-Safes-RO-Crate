# Agent Resource Package (ARP) Profile

!!! note
    This is a working draft of an RO-Crate profile for EOSC AIssistant. It is not a Five Safes RO-Crate module and does not build on the Five Safes core: it is drafted here until it moves to its own repository. A Five Safes RO-Crate that records an agent's use in a TRE refers to an ARP as described in [AI Agent Execution](ai-agent-execution.md).

Authors:

1. Stian Soiland-Reyes, The University of Manchester <https://orcid.org/0000-0001-9842-9718>

* Permalink: <https://w3id.org/eosc-aissistant/arp-profile/0.1>, a version of <https://w3id.org/eosc-aissistant/arp-profile>
* Version: 0.1
* Status: Working Draft
* Published: 2027-XX-XX
* Profile Crate: [ro-crate-metadata.json](agent-resource-package/ro-crate-metadata.json) (<a href="ro-crate-preview.html">preview</a>), with <a href="rules/">machine-actionable rules</a> and [SHACL shapes](agent-resource-package/shacl/arp/0.1/must/0_masp_rules.ttl) generated from them
* JSON-LD context: [context.jsonld](agent-resource-package/context.jsonld)
* Examples: a [minimal ARP](agent-resource-package/example-minimal/ro-crate-metadata.json) (<a href="example-minimal/ro-crate-preview.html">preview</a>), and a full one for the [Exploratory Research Agent](agent-resource-package/example/ro-crate-metadata.json) (<a href="example/ro-crate-preview.html">preview</a>)
* Comments and suggestions: <https://github.com/eScienceLab/Five-Safes-RO-Crate/issues>

_The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD", "SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this document are to be interpreted as described in BCP 14 [[RFC2119](https://doi.org/10.17487/RFC2119)] [[RFC8174](https://doi.org/10.17487/RFC8174)] when, and only when, they appear in all capitals, as shown here._

## Scope

An **Agent Resource Package** (ARP) is a structured description and collection of the reusable resources of a research agent: the knowledge resources, methods, models, software, tools and evaluation assets needed to specify, develop, configure, operate, evaluate and reuse it. Resources are included as files or referenced externally, with metadata on their identity, versions, relationships, provenance and conditions of access and reuse. An ARP is an [RO-Crate 1.3](https://www.researchobject.org/ro-crate/specification/1.3/), with `ro-crate-metadata.json` as its manifest.

An ARP lets someone identify and gather the resources needed to configure, and potentially run, the agent, subject to access rights and technical requirements. It describes the reusable agent. It leaves out:

- runtime state, memory contents, sessions, execution histories and traces, and the inputs and outputs of individual runs. An ARP MAY include a reusable state schema, but not the state of a run. The results and provenance of a run belong in a separate RO-Crate, such as a [Process Run Crate](https://w3id.org/ro/wfrun/process), which refers to the ARP;
- credentials, which stay in the deployment environment.

Each agent includes only the resources relevant to its purpose, and the package can grow as they become available. Shared models, corpora and services are described once and referenced by several packages.

## Conformance

An ARP MUST conform to RO-Crate 1.3, and declares this profile in its Root Data Entity's `conformsTo` (see: [The Package](#the-package)). The draft ARP requirements distinguish three stages; this version of the profile defines the first:

Requirements use the key words of BCP 14: MUST, SHOULD and MAY. What the draft ARP requirements call "could" is MAY here.

| Resource or capability | Valid ARP (this profile) | Deployable instance (proposed) | Scientific quality (proposed) |
|---|---|---|---|
| RO-Crate metadata: [the package](#the-package) | MUST | MUST | MUST |
| [The agent](#the-agent), and its [agent definition](#the-agent-definition) | MUST | MUST | MUST |
| [State schema](#state-schema) | MUST | MUST | MUST |
| [Agent type](#agent-and-tool-types) | SHOULD | MUST | MUST |
| Agent definition in a published format, such as the Open Agent Specification | SHOULD | MUST, if a declarative runtime is used | To be agreed |
| [A2A Agent Card](#agent-cards) | SHOULD, as a template, where the agent is called through A2A | MUST, for A2A | MUST, for networked agents |
| [Output description](#output-description) | SHOULD | SHOULD | SHOULD |
| [Tools](#tools-and-interfaces), where the agent uses any | SHOULD | MUST | MUST |
| [Tool type](#agent-and-tool-types) | MAY | SHOULD | SHOULD |
| [Subagents](#subagents), where the agent uses any | SHOULD | MUST | MUST |
| Runtime dependencies and bindings, such as a [harness and container image](#harnesses-and-containers) | MAY | MUST | Versioned |
| [Models](#models) | MAY | SHOULD | MUST |
| [Methodology](#methodology-and-policies) | MAY | MAY | SHOULD |
| [Development and training data](#data-and-benchmarks) | MAY | MAY | SHOULD |
| [Evaluation benchmark](#data-and-benchmarks) | MAY | Not needed to run | MUST (proposed) |
| Provenance and security needs | Declared where they apply | Enforced | Provenance expected |

The draft ARP requirements from the AIssistant perspective mark the agent definition and the state schema as mandatory, and these are the MUSTs of a valid ARP. The earlier architecture briefing proposed the state schema as recommended; this draft follows the later document.

The later stages could become profiles of their own, such as `https://w3id.org/eosc-aissistant/arp-profile/0.1/deployable`, each `isProfileOf` this one, so that a package declares in `conformsTo` every stage it meets.

The [MASP rules](#machine-actionable-rules) check the requirements of a valid ARP.

## The Package

The Root Data Entity describes the package as a whole.

| Property | Requirement | Description |
|---|---|---|
| `conformsTo` | MUST include `https://w3id.org/eosc-aissistant/arp-profile/0.1` | Described by a contextual entity typed `["CreativeWork", "Profile"]`, which MAY identify `https://w3id.org/eosc-aissistant/arp-profile` with `dct:isVersionOf`. |
| `name`, `description` | MUST | What the package holds and what the agent does. |
| `version` | MUST, exactly one | The package's version, as text. |
| `datePublished` | MUST, exactly one | When this version was published. |
| `license` | MUST | The package's licence, preferably an SPDX IRI. Resources MAY carry their own licences. |
| `mainEntity` | MUST, exactly one | [The agent](#the-agent). |
| `hasPart` | MUST | The package's folders and files. Every data entity MUST be reachable from the Root Data Entity through `hasPart`, directly or through folders. |
| `identifier` | SHOULD | The package's persistent identifier, such as `https://w3id.org/eosc-aissistant/arp/exploratory-research/0.1.0-baseline`. |
| `publisher` | SHOULD | The organisation that publishes the package. |

## The Agent

The agent is the Root Data Entity's `mainEntity`: one exact version of the software the package describes.

| Property | Requirement | Description |
|---|---|---|
| `@id` | MUST be an absolute IRI, and SHOULD be a w3id IRI that includes the version | Such as `https://w3id.org/eosc-aissistant/agents/exploratory-research/0.1.0-baseline`. Other RO-Crates, such as a run's, name the agent by this IRI. A `urn:` identifier SHOULD NOT be used, as it cannot be resolved. |
| `@type` | MUST include `SoftwareApplication` and `ai:AIAgent` | The DPV AI term for a software agent that uses AI technologies. |
| `name`, `description` | MUST | |
| `version` | MUST, exactly one | As text, such as `"0.1.0-baseline"`. |
| `url` | MUST | Where the agent or its documentation is found, as RO-Crate requires of software. |
| `dct:isVersionOf` | SHOULD | The agent across its versions: a version-less IRI, such as `https://w3id.org/eosc-aissistant/agents/exploratory-research`, typed `["CreativeWork", "ai:AIAgent"]`. |
| `license` | SHOULD | The agent's licence, such as `https://spdx.org/licenses/Apache-2.0`. |
| `publisher` | SHOULD | The organisation that leads the agent's development. |
| `maintainer` | MAY | The organisations or people who maintain it. |
| `fair4ml:intendedUse` | SHOULD | What the agent is for, and where its scope ends, such as tasks it hands off to other agents. |
| `hasPart` | SHOULD | The [agent definition](#the-agent-definition) and the configuration it runs with. |
| `subjectOf` | SHOULD | The [Agent Card](#agent-cards) and deployment descriptors. |
| `ai:hasModel` | SHOULD | Each [model](#models) the agent calls. |
| `ai:hasCapability` | MAY | What the agent can do, as DPV AI capabilities such as `ai:InformationRetrieval`, `ai:TextClassification` and `ai:AutomaticSummarisation`. |
| `dpv:hasHumanInvolvement` | MAY | How people take part in the agent's work, such as `dpv:HumanInvolvementForVerification` where a person confirms uncertain decisions. |
| `softwareRequirements` | SHOULD | The [harness](#harnesses-and-containers) the agent runs in, and other dependencies, such as a requirements file. |
| `agentType` | SHOULD | The [kind of agent](#agent-and-tool-types), so that a platform can tell whether it can run it. |

```json
{
  "@id": "https://w3id.org/eosc-aissistant/agents/exploratory-research/0.1.0-baseline",
  "@type": ["SoftwareApplication", "ai:AIAgent"],
  "name": "Exploratory Research Agent",
  "version": "0.1.0-baseline",
  "description": "Surveys scholarly literature, identifies relevant FAIR datasets, and synthesizes existing findings.",
  "url": "https://agents.cloud.ai4eosc.eu/eosc-aissistant/exploratory-research",
  "agentType": [
    {"@id": "https://w3id.org/eosc-aissistant/arp-profile/terms/A2A"},
    {"@id": "https://w3id.org/eosc-aissistant/arp-profile/terms/AgentSpecWorkflow"}
  ],
  "dct:isVersionOf": {"@id": "https://w3id.org/eosc-aissistant/agents/exploratory-research"},
  "license": {"@id": "https://spdx.org/licenses/Apache-2.0"},
  "publisher": {"@id": "https://core.ac.uk/"},
  "fair4ml:intendedUse": "Covers broad literature discovery, PRISMA-aligned screening, dataset identification, and thematic synthesis. Deep claim verification is handed off to the Knowledge Validation and Interpretation Agent.",
  "ai:hasModel": {"@id": "https://platform.openai.com/docs/models/gpt-4o"},
  "ai:hasCapability": [
    {"@id": "https://w3id.org/dpv/ai#InformationRetrieval"},
    {"@id": "https://w3id.org/dpv/ai#TextClassification"}
  ],
  "dpv:hasHumanInvolvement": {"@id": "https://w3id.org/dpv#HumanInvolvementForVerification"}
}
```

## Resources

### The Agent Definition

An ARP MUST contain at least one agent definition: the file that defines the agent's workflow, the models it calls and the tools it uses. Where the definition is several files, such as LangGraph code with its container files, the main file is the agent definition, and the folder holding the files carries `arp:AgentDefinition` as well. RO-Crate 1.3 requires a `ComputationalWorkflow` to be a `File`, so the folder is a plain `Dataset`.

| Property | Requirement | Description |
|---|---|---|
| `@type` | MUST include `File`, `SoftwareSourceCode` and `ComputationalWorkflow` | As [Workflow RO-Crate](https://w3id.org/workflowhub/workflow-ro-crate/) describes a workflow. |
| `conformsTo` | SHOULD include the exact version of the format the definition is written in, where it follows a published one, and the [Bioschemas ComputationalWorkflow profile](https://bioschemas.org/profiles/ComputationalWorkflow/1.0-RELEASE) | The format SHOULD be the [Open Agent Specification](https://oracle.github.io/agent-spec/), such as `https://oracle.github.io/agent-spec/26.1.0/`. Code written for a framework, such as LangGraph, follows no published format: its `programmingLanguage` and the agent's `agentType` say what it is. |
| `programmingLanguage` | SHOULD | The format or language, as a `ComputerLanguage` with `name`, `url` and `version`. |
| `additionalType` | SHOULD include `arp:AgentDefinition` | |
| `runtimePlatform` | SHOULD | Each [harness](#harnesses-and-containers) that can run the definition. |
| `hasPart` | MAY | Prompts and other files the definition refers to. |

### Agent and Tool Types

A platform such as AIssistant needs to tell from the metadata whether it can run an agent, and how. The agent's `agentType` (`arp:agentType`) SHOULD say what kind of agent it is, and a tool's `toolType` (`arp:toolType`) MAY say what kind of tool it is. Each value is a term from the [ARP term set](#agent-resource-package-terms), and a type that combines several aspects is several values, not one string:

| Aspect | Terms | Draft value it replaces |
|---|---|---|
| How it is called | `arp:A2A`, `arp:MCP` | `a2a`, `mcp` |
| How it is built | `arp:AgentSpecWorkflow`, `arp:LangGraph`, `arp:HarnessWithSkills` | `workflow`, `langgraph`, `harness+skills+llm` |
| Where it runs | `arp:Local`, `arp:External` | `local`, `external` |

So `a2a+workflow` becomes `arp:A2A` and `arp:AgentSpecWorkflow`, and `mcp+external` becomes `arp:MCP` and `arp:External`. New terms can be added to the term set, and old ones deprecated, without changing the profile. The types are a quick way to choose an agent; they SHOULD agree with the `conformsTo` of its files, which gives the exact versions.

```json
{
  "@context": [
    "https://w3id.org/ro/crate/1.3/context",
    {
      "arp": "https://w3id.org/eosc-aissistant/arp-profile/terms/",
      "agentType": "arp:agentType",
      "toolType": "arp:toolType"
    }
  ],
  "@graph": [
    {
      "@id": "https://w3id.org/eosc-aissistant/agents/example-minimal/0.1.0",
      "@type": ["SoftwareApplication", "ai:AIAgent"],
      "agentType": [
        {"@id": "https://w3id.org/eosc-aissistant/arp-profile/terms/A2A"},
        {"@id": "https://w3id.org/eosc-aissistant/arp-profile/terms/AgentSpecWorkflow"}
      ]
    }
  ]
}
```

### Agent Cards

An A2A Agent Card describes how other agents discover and call the agent. It is a `File` that is `about` the agent, with `additionalType` `arp:AgentCard` and `conformsTo` the exact A2A version it follows. A card holding a service `url` describes one deployment: an ARP that several organisations deploy holds a template card, and each deployment publishes its own at `/.well-known/agent-card.json`.

### Tools and Interfaces

Each tool or service the agent can call is described by a `File` with `additionalType` `arp:ToolInterface`, such as an MCP `server.json` or an OpenAPI document, that is `about` the service. The service is a `SoftwareApplication` with `name`, `url`, `version` and, where known, `codeRepository`, and `conformsTo` the protocol version it implements. Endpoints and credentials of a particular deployment are not part of the package. A tool MAY carry a [`toolType`](#agent-and-tool-types).

A local tool, built from the package and run in a container, is a folder with its code and container files: its `Dockerfile` `conformsTo` the [Dockerfile reference](https://docs.docker.com/reference/dockerfile/), and its `docker-compose.yaml` the [Compose Specification](https://compose-spec.io/). Neither has a versioned identifier, so the files conform to these version-less ones.

### Subagents

An agent that hands work to other agents lists each of them in its `hasPart`. A subagent is described as an agent of its own, typed `SoftwareApplication` and `ai:AIAgent`, with `name`, `version`, `url` and an `agentType`:

- an external subagent, reached as a service, is described by its Agent Card, which is `about` it, and its `url` is its endpoint;
- a local subagent has its own agent definition and container files in the package;
- a subagent shared by several packages MAY have an ARP of its own, referenced as an RO-Crate: a `Dataset` whose `@id` is that ARP's identifier and whose `conformsTo` includes `https://w3id.org/ro/crate`.

The folder holding the subagents carries `arp:Subagents`.

### Output Description

An output description says what the agent produces and how to use it, for example for handoff to another agent. It is a file with `arp:OutputDescription` that is `about` the agent. Where it is written as a JSON Schema, it `conformsTo` JSON Schema, and can then be checked.

### Data and Benchmarks

Data and benchmarks have different roles, and the package keeps them apart:

- **development and training data**, such as few-shot examples or fine-tuning data, carry `arp:DevelopmentData` and the DPV AI term for their role, `ai:TrainingData` or `ai:ValidationData`;
- a **benchmark** is a `Dataset` with `arp:Benchmark` that holds held-out evaluation data with reference answers (`arp:BenchmarkData`, and `ai:TestingData`), the task and metrics, and the code that scores the agent (`arp:EvaluationScript`). Evaluation data SHOULD NOT also be development or training data.

A [Croissant](https://docs.mlcommons.org/croissant/docs/croissant-spec.html) description of a dataset is a `File` that is `about` the data and `conformsTo` `http://mlcommons.org/croissant/1.0`; the data is `subjectOf` it. Large or restricted data is referenced by an absolute IRI, with its access conditions, instead of being included.

### Models

A model the agent calls is an entity of its own, named by the agent's `ai:hasModel` and by the model configuration that is `about` it:

| Property | Requirement | Description |
|---|---|---|
| `@id` | MUST be an absolute IRI | Identifies one exact model version, such as a dated snapshot of a hosted model or a pinned revision of a model repository, such as `https://huggingface.co/<org>/<model>/tree/<revision>`. A label that a provider can point to a different model later, such as `gpt-4o`, does not identify a version, and the package SHOULD say so in the model's `description`. |
| `@type` | MUST include `CreativeWork`, `File` or `Dataset`, and SHOULD include `ai:TrainedModel` or a narrower DPV AI term, such as `ai:LLM`, `ai:FineTunedModel` or `ai:GPAIModel` | `File` or `Dataset` for a model whose files are included or downloadable, `CreativeWork` for a model available only as a service. |
| `name`, `version` | SHOULD | `version` is the provider's label for the exact version. |
| `publisher` | SHOULD | The organisation that provides the model. |
| `license` | SHOULD | The model's licence or terms of use. |
| `fair4ml:fineTunedFrom` | SHOULD, on a fine-tuned model or adapter | The exact base model version. |
| `fair4ml:trainedOn`, `fair4ml:validatedOn`, `fair4ml:testedOn` | MAY, on a model trained for the agent | Its training, validation and test data. |

A model card is a `CreativeWork` that is `about` the model.

### Harnesses and Containers

A **harness** is the software that runs the agent: it loads the agent definition, calls the models and tools, and manages the agent's steps. A package can name the harnesses it was built and tested with, and the container image each runs in, so that someone else can run the agent the same way. Naming a harness does not tie the agent to it: an agent definition written in Agent Spec can list several.

A harness is a `SoftwareApplication`:

| Property | Requirement | Description |
|---|---|---|
| `@id` | MUST be an absolute IRI | One exact release, such as a tag of the harness's repository. |
| `name`, `version`, `url` | MUST | As RO-Crate requires of software. |
| `additionalType` | SHOULD include `arp:Harness` | Also the component term `arp:ModelsAndSoftware`, as a harness is usually held outside the package. |
| `codeRepository`, `license` | SHOULD | |
| `containerImage` | SHOULD | The container image the harness runs in, or the image's URL. |

The agent names the harness with `softwareRequirements`, and the agent definition names each harness that can run it with `runtimePlatform`. Configuration that binds the definition to one harness, such as tool bindings or an adapter configuration, is a file with `arp:HarnessBinding` that is `about` the harness. Credentials and the endpoints of a particular deployment are not part of the package.

A container image is described as in the [Process Run Crate profile](https://www.researchobject.org/workflow-run-crate/profiles/process_run_crate/#representing-container-images): a `ContainerImage` with `additionalType` `DockerImage` or `SIFImage`, `registry`, `name`, `tag` and, to identify the exact image, `sha256`. These terms come from the [Workflow Run Crate vocabulary](https://w3id.org/ro/terms/workflow-run), so the package adds its context, `https://w3id.org/ro/terms/workflow-run/context`, after the RO-Crate context. Workflow Run Crate defines `containerImage` on a `CreateAction`, the run that used the image; an ARP records no runs, so this profile uses it on the harness.

The example names TIB's AIssistant platform as a stand-in for the EOSC AIssistant reference harness, with a placeholder image:

```json
[
  {
    "@id": "https://gitlab.com/TIBHannover/aissistant/platform/-/tags/v2.5.4",
    "@type": "SoftwareApplication",
    "name": "TIB AIssistant platform",
    "version": "2.5.4",
    "url": "https://gitlab.com/TIBHannover/aissistant/platform",
    "codeRepository": "https://gitlab.com/TIBHannover/aissistant/platform",
    "license": {"@id": "https://spdx.org/licenses/MIT"},
    "additionalType": [
      {"@id": "https://w3id.org/eosc-aissistant/arp-profile/terms/Harness"},
      {"@id": "https://w3id.org/eosc-aissistant/arp-profile/terms/ModelsAndSoftware"}
    ],
    "containerImage": {"@id": "#reference-harness-image"}
  },
  {
    "@id": "#reference-harness-image",
    "@type": "ContainerImage",
    "additionalType": {"@id": "https://w3id.org/ro/terms/workflow-run#DockerImage"},
    "registry": "registry.example.org",
    "name": "eosc-aissistant/reference-harness",
    "tag": "2.5.4"
  }
]
```

### State Schema

An ARP MUST include a state schema, which describes the agent's reusable state and outputs, such as the counts and records a review produces. It is a JSON Schema `File` with `additionalType` `arp:StateSchema` and `conformsTo` its meta-schema, such as `https://json-schema.org/draft/2020-12/schema`. A state exported by a run of the agent `conformsTo` the state schema's `$id`, so that another instance can read it.

### Methodology and Policies

Protocols, criteria and templates the agent follows are files with `arp:Protocol`, `arp:Criteria` or `arp:Template`, with their `version`. A file holding a copy of a published guideline, such as the PRISMA 2020 checklist, `encodesCreativeWork` the guideline, identified by its DOI. An audit or logging policy is a file with `arp:AuditPolicy` and `dpv:Policy`.

## Components

The draft ARP specifications give each kind of resource a numbered folder, such as `1_methodology/` and `5_evaluation_benchmarks/`, so that the folder's name says what its files are for. In this profile, folder names and their numbers carry no meaning: a folder's component term says what it holds. Relying on names has several drawbacks:

- the meaning is in a name, which no metadata records and which drafts already number and spell differently (`3_data_and_infrastructure` and `3_tools`; `6_provenance_and_reproducibility` and `7_provenance_and_reproducibility`);
- one folder can hold several kinds of resource, such as workflows and skills, or models and software, and a resource can serve more than one purpose;
- a resource held outside the package, such as a model on Hugging Face or an MCP server in its own repository, has no folder;
- a rule such as "the folder needs to exist but can be empty" checks a directory, not the resources in it. An ARP need not have empty folders: a component it does not have is simply absent.

There are four ways to record the kind of a resource in the metadata instead:

| Approach | Strengths | Weaknesses |
|---|---|---|
| A new `@type` for each kind, such as `arp:Methodology` | Selects entities by type. | Each type needs a context entry or a full IRI. Tools that know only schema.org ignore it. A kind of resource is a role, which `@type` is not meant for. |
| A term in `additionalType`, such as `https://w3id.org/eosc-aissistant/arp-profile/terms/Methodology` | Needs no context change. Works on a directory, a file and an external resource alike, and allows several values. Five Safes RO-Crate modules use the same approach to select checks, and MASP rules and SHACL shapes can test for it. | The terms have to be defined and published, as in the Profile Crate. |
| Inferring the kind from `conformsTo` and `encodingFormat` | Needs nothing new. | Works only where a standard is specific to one kind, such as an Agent Card. Development and test data are both JSON Lines with a Croissant description. |
| A nested RO-Crate for each component | Lets a large or shared resource, such as a corpus or a benchmark, be versioned and cited on its own. | Too heavy as the default for a few files. |

The recommended approach is `additionalType`, with terms at two levels:

- **component terms**, one for each kind of folder, on the `Dataset` of that folder, or on a single resource outside any folder;
- **resource terms**, on each file or external resource, for what it is within its component, such as an Agent Card or a prompt.

The component terms follow the component names the draft ARP manifest uses, such as `models_and_software`, so a manifest written that way converts to the RO-Crate one to one. Each covers one or more of the components of the ARP's conceptual definition. A folder MAY carry several component terms, and a component MAY be spread over several folders.

The numbered folders can stay as a convention for people, and a requirement such as "an ARP has an agent definition" becomes "the Root Data Entity reaches, through `hasPart`, an entity whose `additionalType` includes `arp:AgentDefinition`". The terms form a version-less `DefinedTermSet`, `https://w3id.org/eosc-aissistant/arp-profile/terms/`, so that a term keeps its IRI across versions of the ARP profile; the prefix `arp:` stands for that namespace. They are listed under [Terms and Context](#terms-and-context), and in the Profile Crate. An ARP MAY also describe the terms it uses as `DefinedTerm` entities with `inDefinedTermSet`, so that its preview shows their names; the Profile Crate describes them in any case.

| Component term | Requirement | Manifest key | Folder in the full example | Folder in the minimal example | Resource terms |
|---|---|---|---|---|---|
| `arp:WorkflowsAndSkills` | MUST, as it holds the agent definition | `workflows_and_skills` | `2_workflows_and_skills/` | `2_agent_definition/` | `arp:AgentDefinition`, `arp:AgentCard`, `arp:Prompt`, `arp:Skill`, `arp:OutputDescription` |
| `arp:Provenance` | MUST, as it holds the state schema | `provenance` | `7_provenance_and_reproducibility/` | `7_provenance_and_reproducibility/` | `arp:StateSchema`, `arp:AuditPolicy` |
| `arp:ToolsAndInterfaces` | SHOULD, where the agent uses tools | `tools_and_interfaces` | `3_data_and_infrastructure/` | `3_tools/` | `arp:ToolInterface` |
| `arp:Subagents` | SHOULD, where the agent uses subagents | none | none | `4_subagents/` | `arp:AgentCard`, `arp:AgentDefinition` |
| `arp:ModelsAndSoftware` | MAY | `models_and_software` | `6_models_and_software/` | none | `arp:ModelConfiguration`, `arp:DeploymentDescriptor`, `arp:Harness`, `arp:HarnessBinding` |
| `arp:Methodology` | MAY | `methodology` | `1_methodology/` | none | `arp:Protocol`, `arp:Criteria`, `arp:Template` |
| `arp:TrainingAndDev` | MAY | `training_and_dev` | `4_training_and_dev/` | none | `arp:DevelopmentData` |
| `arp:EvaluationBenchmarks` | MAY | `evaluation_benchmarks` | `5_evaluation_benchmarks/` | `6_evaluation_benchmark/` | `arp:Benchmark`, `arp:BenchmarkData`, `arp:EvaluationScript` |

A requirement on a component is met by the resources it requires, wherever they are: an ARP whose agent definition is in a folder called `agent/`, tagged `arp:WorkflowsAndSkills`, meets it as well as one that uses `2_agent_definition/`. A resource held outside any folder, such as an external model or MCP server, carries the component term itself.

The two examples number their folders differently, and the full example's `3_data_and_infrastructure/` holds tool descriptions despite its name: in both, the terms say what each folder holds.

In the full example, each folder, including `2_workflows_and_skills/prompts/`, is reachable from the Root Data Entity through `hasPart`, and is a `Dataset` with its component terms, each file has a resource term, and the external model and MCP server carry the component term of the component they belong to, as they have no folder. The example describes each term it uses as a `DefinedTerm`. The development and test splits are also marked with the DPV terms `ai:ValidationData` and `ai:TestingData`.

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

## Formats and Standards

An agent's resources are mostly JSON and YAML files, and the media type alone does not say what a file holds: an Agent Card, an MCP server description and a state schema are all `application/json`. A file whose content follows a published format or schema SHOULD therefore name it with `conformsTo`:

- `encodingFormat` gives the syntax, such as `application/json`; `conformsTo` gives the kind of document.
- The target's `@id` identifies the exact version: the schema's `$id` for a format defined by a JSON Schema, otherwise a versioned specification URL or a DOI. A URL that always points to the latest version, such as `https://a2a-protocol.org/latest/specification/`, MUST NOT be used, as its meaning changes with each release.
- The [Profile Crate](agent-resource-package/ro-crate-metadata.json) describes the standards this profile recognises, so a package need not describe them again. A package that uses another standard SHOULD describe it as an entity of its own, typed `["CreativeWork", "Profile"]` as RO-Crate 1.3 types the targets of `conformsTo`, with `name` and `version`.
- The versioned entity SHOULD identify the standard as a whole with `dct:isVersionOf`: an entity with a version-less `@id`, typed `["CreativeWork", "Standard"]` (see: [Selecting by Standard](#selecting-by-standard)). A standard that has no versions, such as JSON Lines, is the target of `conformsTo` itself, and is typed `Profile`.
- The version MUST match the version the file declares, where it declares one, such as `agentspec_version` in an Agent Spec file or `$schema` in a JSON file.
- `Standard` (`dct:Standard`) is what RO-Crate 1.3 uses for the targets of `encodingFormat`, such as a PRONOM format; a `Profile` (`prof:Profile`) is itself a kind of `dct:Standard`.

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
    "@type": ["CreativeWork", "Profile"],
    "name": "Agent2Agent (A2A) Protocol Specification",
    "version": "0.2.6",
    "dct:isVersionOf": {"@id": "https://a2a-protocol.org/"}
  },
  {
    "@id": "https://a2a-protocol.org/",
    "@type": ["CreativeWork", "Standard"],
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
| Dockerfile | The build file of a container for a local tool, subagent or harness | `{"@id": "https://docs.docker.com/reference/dockerfile/"}` | None: the reference has no versions | `encodingFormat` is `text/plain`. |
| Compose Specification | A `docker-compose.yaml` that runs local containers | `{"@id": "https://compose-spec.io/"}` | None: its JSON Schema has no absolute `$id` | `encodingFormat` is `application/yaml`. |
| Agent Skills | A skill folder with a `SKILL.md`, with `additionalType` `arp:Skill` | `{"@id": "https://agentskills.io/specification"}` | None yet: the specification has no versions | The skill folder is a `Dataset` with its own `version`. |
| Protocols and checklists, such as PRISMA 2020 | A methodological guideline the agent follows | Not applicable | None: a guideline is not a file format | The packaged file `encodesCreativeWork` the guideline, identified by its DOI, such as `https://doi.org/10.1136/bmj.n71`, and typed `["CreativeWork", "HowTo"]` with its `version`: the file and the guideline are separate entities, so the same guideline can be packaged in several formats. |

### Selecting by Standard

A consumer often asks which files are Agent Cards, whatever their A2A version, and a profile often says which standards it accepts, while each file must still record the exact version it follows. There are several ways to give a standard a version-less identifier as well:

| Approach | Strengths | Weaknesses |
|---|---|---|
| `conformsTo` both the versioned and the version-less `@id` | Selected without following a link. | Two values that say different things: a reader cannot tell which version the file follows without comparing them, and RO-Crate recommends a single `conformsTo` where the version matters, as on the metadata descriptor. |
| `conformsTo` the version-less `@id`, with the version in another property of the file | One value to select by. | No standard property says which version of a standard a file follows: `version` is the file's own version. |
| A pattern on the versioned IRI, such as `^https://a2a-protocol.org/v[0-9.]+/specification/$` | Needs no extra entities. | Each standard needs its own pattern, which breaks when the publisher changes its URLs. |
| Version-less identifiers minted by the ARP profile, such as `https://w3id.org/eosc-aissistant/arp-profile/terms/A2A` | Under the profile's control. | Duplicates identifiers the publishers already have, and needs keeping in step with them. |
| `conformsTo` the versioned `@id`, whose entity identifies the version-less one with `dct:isVersionOf` | The file states one exact version, and the standard is one link away. The Five Safes RO-Crate profile uses the same property to link an activity record and its snapshots. | A query follows two links, such as the SPARQL path `dct:conformsTo/dct:isVersionOf`. |

The last approach is recommended. The version-less `@id` is the publisher's own: the standard's home page or repository where it has no version-less specification URL. A standard without versions, such as JSON Lines, is the target of `conformsTo` directly. The [Profile Crate](agent-resource-package/ro-crate-metadata.json) lists the version-less entity of each standard it recognises, and the versions this draft recommends with `dct:hasVersion`.

A model the agent uses is described as in [Models](#models). Where the ARP holds a model card or describes a model fine-tuned for the agent, the [FAIR4ML](https://w3id.org/fair4ml) 0.1.0 properties `fair4ml:fineTunedFrom`, `fair4ml:trainedOn`, `fair4ml:validatedOn` and `fair4ml:testedOn` MAY record its base model and the role of each dataset.

## Terms and Context

### Agent Resource Package Terms

The terms form the version-less `DefinedTermSet` `https://w3id.org/eosc-aissistant/arp-profile/terms/`. Each term's IRI is that namespace followed by its name, such as `https://w3id.org/eosc-aissistant/arp-profile/terms/AgentCard`, and the prefix `arp:` stands for the namespace. The Profile Crate describes every term, so a package need not describe the terms it uses. A package MAY still describe them as `DefinedTerm`s, so that its own preview shows their names, as the full example does; the minimal example does not.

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
| `arp:Skill` | A resource | Instructions and resources that a model loads to perform a task, such as a folder with a SKILL.md in the Agent Skills format. |
| `arp:Prompt` | A resource | Instructions given to a model at one step of the workflow. |
| `arp:ToolInterface` | A resource | A description of a tool or service the agent can call. |
| `arp:DevelopmentData` | A resource | Examples used while developing the agent, such as few-shot examples. |
| `arp:Benchmark` | A resource | A task with evaluation data, reference answers and a scoring method. |
| `arp:BenchmarkData` | A resource | Held-out evaluation records with reference answers. |
| `arp:EvaluationScript` | A resource | Code that runs the agent on a benchmark and scores it. |
| `arp:ModelConfiguration` | A resource | Settings for calling a model, such as its endpoint and parameters. |
| `arp:DeploymentDescriptor` | A resource | Metadata needed to deploy the agent on a platform. |
| `arp:Subagents` | A component: on the `Dataset` of a folder | Other agents the agent calls or hands work to, each described as an agent. |
| `arp:OutputDescription` | A resource | What the agent produces and how to use it, for example for handoff to another agent. |
| `arp:Harness` | A resource | Software that runs the agent: it loads the agent definition, calls the models and tools, and manages the agent's steps. |
| `arp:HarnessBinding` | A resource | Configuration that binds the agent definition to one harness, such as tool bindings or an adapter configuration. |
| `arp:StateSchema` | A resource | A schema for the agent's reusable state and outputs. |
| `arp:AuditPolicy` | A resource | Which events of a run are logged for audit. |

The term set also defines two properties and the values they take (see: [Agent and Tool Types](#agent-and-tool-types)):

| Term | Used on | Meaning |
|---|---|---|
| `arp:agentType` | A property of an agent | The kind of agent, as one or more of the terms below. |
| `arp:toolType` | A property of a tool, or of a file or folder that describes or implements one | The kind of tool, as one or more of the terms below. |
| `arp:A2A` | A value of `agentType` or `toolType` | Called through the Agent2Agent protocol. |
| `arp:MCP` | A value of `toolType` | Called through the Model Context Protocol. |
| `arp:AgentSpecWorkflow` | A value of `agentType` | Defined as a workflow in the Open Agent Specification. |
| `arp:LangGraph` | A value of `agentType` | Implemented with LangGraph. |
| `arp:HarnessWithSkills` | A value of `agentType` | A general harness that gives a language model skills and tools, without a fixed workflow. |
| `arp:Local` | A value of `agentType` or `toolType` | Runs where the agent is deployed, typically from a container built from the package. |
| `arp:External` | A value of `agentType` or `toolType` | Runs elsewhere, as a service reached through its endpoint. |

#### Mappings to Other Vocabularies

No published vocabulary has terms for prompts, skills, Agent Cards or harnesses: DPV and its AI and Technology extensions have none, schema.org has none, and Wikidata has items for the protocols but not as part of a system of types. The profile therefore defines its own terms, and the Profile Crate relates them to the nearest terms elsewhere with SKOS mapping properties, so that a consumer that knows those vocabularies can still place them:

| ARP term | Mapping | Target |
|---|---|---|
| `arp:Prompt`, `arp:Skill` | `skos:broadMatch` | `tech:Instructions` (DPV Technology: "Instructions related to technology") |
| `arp:AgentCard` | `skos:broadMatch` | `tech:Documentation` |
| `arp:ToolInterface`, `arp:OutputDescription`, `arp:StateSchema` | `skos:broadMatch` | `tech:Specification` ("Documentation that specifies requirements that must be satisfied by the technology") |
| `arp:Harness` | `skos:broadMatch` | `tech:OperatingEnvironment` |
| `arp:External` | `skos:broadMatch` | `tech:ProvidedAsService` |
| `arp:MCP` | `skos:closeMatch` | Wikidata [Q133436854](https://www.wikidata.org/wiki/Q133436854), Model Context Protocol |
| `arp:A2A` | `skos:closeMatch` | Wikidata [Q133867455](https://www.wikidata.org/wiki/Q133867455), A2A |

The prefix `tech:` stands for `https://w3id.org/dpv/tech#`. A third-party [MCP Ontology](https://hyperdata.it/xmlns/mcp/) exists, but it is a draft by one author, not known to be in use, so the profile does not map to it.

### Vocabularies

| Vocabulary | Namespace (prefix) | Used for |
|---|---|---|
| [DPV AI extension](https://w3id.org/dpv/ai) 2.3 | `https://w3id.org/dpv/ai#` (`ai:`) | `AIAgent` for the agent; `hasModel`, `hasCapability` and `hasTechnique`; `TrainedModel`, `FineTunedModel`, `LLM` and `GPAIModel` for models; `TrainingData`, `ValidationData` and `TestingData` for the roles of data; `ModelTraining` and `ModelFineTuning` for a recorded training run; capabilities such as `InformationRetrieval`, `TextClassification`, `AutomaticSummarisation` and `QuestionAnswering`. |
| [Data Privacy Vocabulary](https://w3id.org/dpv) 2.3 | `https://w3id.org/dpv#` (`dpv:`) | `hasHumanInvolvement`, with `HumanInvolvementForVerification`, `HumanInvolvementForDecision` or `HumanInvolvementForOversight`; `Policy`; `hasRisk`. |
| [FAIR4ML](https://w3id.org/fair4ml) 0.1.0 | `https://w3id.org/fair4ml#` (`fair4ml:`) | `intendedUse` on the agent; `fineTunedFrom`, `trainedOn`, `validatedOn` and `testedOn` on models. `fair4ml:MLModel` is not required. |
| [Workflow Run Crate terms](https://w3id.org/ro/terms/workflow-run) | `https://w3id.org/ro/terms/workflow-run#`, through the context `https://w3id.org/ro/terms/workflow-run/context` | `ContainerImage`, `DockerImage` and `SIFImage`; `containerImage`, `registry`, `tag` and `sha256`. |
| [Dublin Core Terms](http://purl.org/dc/terms/) | `http://purl.org/dc/terms/` (`dct:`) | `isVersionOf` and `hasVersion`, already bound by the RO-Crate context. |

DPV AI 2.3 also has `ai:hasTrainingData`, `ai:hasValidationData` and `ai:hasTestingData`, but their ranges are shifted by one: `ai:hasTrainingData` ranges over `ai:TestingData`, `ai:hasTestingData` over `ai:ValidationData`, and `ai:hasValidationData` over `ai:TrainingData`. This profile uses the FAIR4ML properties instead until DPV corrects them.

The profile's context binds the prefixes. Its IRI is `https://w3id.org/eosc-aissistant/arp-profile/context`, and a package MAY reference it after the RO-Crate context, or embed its bindings. A package that describes container images also adds the Workflow Run context:

```json
{
  "@context": [
    "https://w3id.org/ro/crate/1.3/context",
    "https://w3id.org/ro/terms/workflow-run/context",
    {
      "arp": "https://w3id.org/eosc-aissistant/arp-profile/terms/",
      "ai": "https://w3id.org/dpv/ai#",
      "dpv": "https://w3id.org/dpv#",
      "fair4ml": "https://w3id.org/fair4ml#",
      "agentType": "arp:agentType",
      "toolType": "arp:toolType"
    }
  ]
}
```

!!! warning
    A prefix that is not bound does not raise a JSON-LD error. Without the `ai` binding, `ai:AIAgent` is read as an IRI whose scheme is `ai`, so the type silently loses its meaning. In `additionalType` and other references, JSON-LD needs the full IRI in `@id`, such as `{"@id": "https://w3id.org/eosc-aissistant/arp-profile/terms/AgentCard"}`.

## Machine-Actionable Rules

The [Profile Crate](agent-resource-package/ro-crate-metadata.json) holds [MASP](https://github.com/Language-Research-Technology/ro-crate-masp) rules for a valid ARP, from which the <a href="rules/">rules page</a> and the [SHACL shapes](agent-resource-package/shacl/arp/0.1/must/0_masp_rules.ttl) are generated. Only unconditional MUST requirements are counts; SHOULD and MAY requirements are suggested properties. The rules require the package's properties, an agent typed `SoftwareApplication` and `ai:AIAgent`, and at least one agent definition typed `SoftwareSourceCode` and `ComputationalWorkflow`. MASP selects entities by type, not by `additionalType`, so the folder and resource terms, and with them the required state schema, are not checked by the rules yet.

```sh
npx --yes --package @crate-works/ro-crate-masp-validator@0.1.0 masp-validate package/ro-crate-metadata.json ro-crate-metadata.json
rocrate-validator validate --extra-profiles-path shacl -p arp-0.1 package/
```

## Examples

The [minimal example](agent-resource-package/example-minimal/ro-crate-metadata.json) (<a href="example-minimal/ro-crate-preview.html">preview</a>) is the ARP minimal requirements example from the AIssistant perspective, completed to conform to this profile, and kept as small as the profile allows: it relies on the Profile Crate to describe the terms and standards it uses. It holds only what is needed to load and run the agent, with an external and a local tool, an external A2A subagent and a local LangGraph subagent, and leaves out the empty folders of the draft. From its draft metadata:

| Draft | In the RO-Crate |
|---|---|
| `agentType` on the `2_agent_definition/` folder, such as `a2a+workflow` | `agentType` on the agent, the Root Data Entity's `mainEntity`, as `arp:A2A` and `arp:AgentSpecWorkflow` |
| `toolType`, such as `mcp+external` | `toolType` as `arp:MCP` and `arp:External` |
| The `arp` namespace `https://some-definition-site.org/arp/terms#` | `https://w3id.org/eosc-aissistant/arp-profile/terms/` |
| Empty `datePublished` and `license` | Values, as RO-Crate requires |
| `4_subagents/` | A folder with `arp:Subagents`; each subagent an agent of its own |
| `output.yaml` | A file with `arp:OutputDescription` |
| `skills/` | A skill folder with `arp:Skill` that `conformsTo` the Agent Skills specification |
| `Dockerfile`, `docker-compose.yaml` | Files that `conformsTo` the Dockerfile reference and the Compose Specification |

The [full example](agent-resource-package/example/ro-crate-metadata.json) (<a href="example/ro-crate-preview.html">preview</a>) packages the EOSC AIssistant Exploratory Research Agent from the draft ARP specification, with content written to show what each component holds in practice:

- **methodology**: the PRISMA 2020 items the agent supports, a search reporting protocol based on PRISMA-S, dataset criteria mapped to the FAIR Guiding Principles, an eligibility criteria template, and a policy for when the agent asks a person to review a decision;
- **workflow**: the Agent Spec workflow, its four prompts and an A2A Agent Card;
- **tools**: MCP server descriptions for CORE, OpenAlex and EOSC search;
- **development data**: six synthetic screening examples, with a Croissant description;
- **benchmark**: screening queries for three systematic reviews of the [SYNERGY dataset](https://doi.org/10.34894/HE6NAQ) (CC0), referenced rather than copied, with a Croissant description, a scoring definition, and a runner that computes recall, precision and work saved over sampling against the reviews' own decisions;
- **models and software**: the model configuration, pinned to the snapshot `gpt-4o-2024-08-06`, AI4OS deployment metadata, and TIB's AIssistant platform as the harness, with a placeholder container image;
- **provenance**: the state schema and a logging policy.

Like the minimal example, it relies on the Profile Crate to describe the terms and standards it uses. The tool endpoints and the container image are placeholders. Its draft manifest maps to the RO-Crate as follows:

| Manifest field | In the RO-Crate |
|---|---|
| `arp_version` | `version` of the Root Data Entity |
| `profile` | `conformsTo` of the Root Data Entity |
| `agent.id`, `name`, `version`, `description`, `license` | The agent, the Root Data Entity's `mainEntity`, with a w3id IRI in place of the `urn:` |
| `agent.lead_organization` | `publisher` and `maintainer` of the agent |
| `agent.scope_boundary` | `fair4ml:intendedUse` of the agent |
| `components` keys, such as `models_and_software` | The component term of the folder, such as `arp:ModelsAndSoftware` |
| `type` of a component item, such as `Protocol` | Its resource term, such as `arp:Protocol` |
| `version` of a component item | `version` of the file |
| `spec`, such as `A2A-0.2` | `conformsTo` the exact version, such as `https://a2a-protocol.org/v0.2.6/specification/` |
| `external_repo` | `codeRepository` of the service the file is `about` |
| `descriptor` | The Croissant file, `about` the data |
| `split` | `ai:ValidationData` or `ai:TestingData` in `additionalType` |
| `runner` | A file with `arp:EvaluationScript` in the benchmark |
