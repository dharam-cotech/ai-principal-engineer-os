# Contributing

This is a living engineering handbook. Contributions should make its guidance clearer,
more verifiable, or easier to maintain.

## Before changing a document

1. Identify the canonical file for the topic.
2. Decide whether the change is a fact, a hypothesis, a decision, or a reflection.
3. Link supporting evidence when it exists.
4. Preserve prior reasoning when a conclusion changes.

## Writing conventions

- Use descriptive headings and short sections.
- Prefer direct language and define uncommon terms.
- Use repository-relative links for content stored here.
- Add a retrieval date to external resources when freshness matters.
- Use ISO 8601 dates (`YYYY-MM-DD`).
- Keep placeholder prompts in blockquotes so they are easy to distinguish from settled
  guidance.
- Avoid copying the same guidance into multiple files; link to the canonical source.

## File conventions

- Use uppercase `SNAKE_CASE.md` for canonical handbook documents and templates.
- Use lowercase kebab-case for project directories.
- Keep each project record in `projects/<project-name>/README.md`.
- Store project-specific ADRs in `projects/<project-name>/decisions/`.

## Review checklist

- [ ] The purpose and intended reader are clear.
- [ ] Claims are supported or explicitly labeled as assumptions.
- [ ] Links resolve and point to canonical sources.
- [ ] Decisions include context and trade-offs.
- [ ] Sensitive, proprietary, and personal data are excluded.
- [ ] The change improves signal without adding avoidable maintenance burden.
