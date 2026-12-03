# Agent Resource Package profile 0.1: machine-actionable rules

These pages are generated from the [MASP](https://github.com/Language-Research-Technology/ro-crate-masp) rules in the Agent Resource Package profile's [Profile Crate](../ro-crate-metadata.json). The [profile specification](../index.html) is normative. The profile is a working draft for EOSC AIssistant, hosted with the Five Safes RO-Crate specification; it is not a Five Safes module.

## Reading the rules

- A valid ARP has a Root Data Entity with the listed properties, an agent typed `SoftwareApplication` and `ai:AIAgent` as its `mainEntity`, and at least one agent definition typed `File`, `SoftwareSourceCode` and `ComputationalWorkflow`. Subagents are agents too, so they follow the same rule.
- A valid ARP also has a state schema, but these rules cannot check it yet: MASP chooses rules by type, and a state schema is a `File` marked by `arp:StateSchema` in `additionalType`.
- MASP chooses rules by type, not by `additionalType`, so the folder and resource terms, such as `arp:ModelsAndSoftware` and `arp:AgentCard`, are suggested properties. Their values, like the targets of `conformsTo`, may be described in the crate or only referenced by IRI, as the Profile Crate describes them.
- The targets of `conformsTo` are expected to be typed `Profile`, and the version-less standards they identify with `dct:isVersionOf` to be typed `Standard`.
- `masp-validate` reports a failing rule only for entities it counts or reaches through a range. The [SHACL shapes](../shacl/arp/0.1/must/0_masp_rules.ttl) for [rocrate-validator](https://github.com/crs4/rocrate-validator) check every entity: `rocrate-validator validate --extra-profiles-path shacl -p arp-0.1 package/`.

${rules.all}
