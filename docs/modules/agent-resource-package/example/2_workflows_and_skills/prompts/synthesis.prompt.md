# Evidence synthesis

Synthesise the evidence from {{included_papers}} and {{candidate_datasets}}.

- Group the papers by theme, and describe the main findings and methods of each theme.
- Every claim must cite at least one DOI or CORE identifier from the included papers.
- Separate established findings from open research gaps, so that a downstream agent can
  formulate research questions from the gaps.
- Report the PRISMA flow with the counts {{prisma_identified_count}} and {{prisma_screened_count}}.

Return `structured_synthesis_report` (Markdown) and `prisma_flow_summary` (JSON).
