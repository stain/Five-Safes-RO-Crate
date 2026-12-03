# Dataset discovery

Find datasets relevant to the research topic.

1. Collect datasets cited by the included papers in {{included_papers}}.
2. Search EOSC with the keywords {{dataset_keywords}}.
3. Keep only datasets that meet every required criterion in the FAIR criteria:
{{dataset_fair_criteria}}

For each dataset, return `dataset_id` (DOI or EOSC identifier), `title`, `repository`, `license`,
`access_url` and a one-sentence `relevance_rationale`.
