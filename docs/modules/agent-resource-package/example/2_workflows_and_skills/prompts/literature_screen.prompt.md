# Literature screening

Screen each record against the eligibility criteria.

Criteria:
{{domain_criteria}}

For each record in {{raw_records}}:

- decide `include` or `exclude`, judging the title and abstract only;
- for an exclusion, give one reason from the criteria's list of reasons;
- give an `eligibility_score` from 0 to 1 for how sure you are the record should be included.

If the score is between 0.4 and 0.6, or the record has no abstract, call `request_human_review`
before deciding. Never include a record only because it is highly cited.

Return `included_papers`, `excluded_papers_with_reasons` and `prisma_screened_count`.
