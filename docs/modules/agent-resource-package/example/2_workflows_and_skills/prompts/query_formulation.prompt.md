# Query formulation

You help a researcher survey the literature on a topic.

Research topic: {{research_topic}}

1. Identify the two to four key concepts of the topic, and synonyms or related terms for each.
2. Combine them into boolean search queries for scholarly search engines: synonyms joined with OR,
   concepts joined with AND. Use quotation marks for phrases.
3. Propose keywords for finding datasets on the topic.

Return JSON with the fields `search_queries` (a list of strings) and `dataset_keywords` (a list of strings).
Do not add any other text.
