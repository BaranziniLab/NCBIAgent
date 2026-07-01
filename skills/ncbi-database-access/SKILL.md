---
name: ncbi-database-access
description: Use NCBIAgent when working with NCBI databases data, APIs, local tools, provenance, or reproducibility checks from inside BioRouter.
license: Apache-2.0
user-invocable: false
---

# NCBIAgent Skill

Use this extension to search/fetch/link NCBI records and keep accession, database, query, and date provenance in the answer.

## Operating rules

- Start with `get_ncbiagent_status` to confirm configured API targets, optional credentials, and command availability.
- Use `list_ncbiagent_api_targets` before constructing API paths.
- Prefer read-only `GET` API calls while exploring.
- Do not use mutation-capable API methods unless the user explicitly approves the exact platform, resource, and expected side effect.
- Use `plan_ncbiagent_command` before local or remote execution.
- Do not run `run_ncbiagent_command` unless the user has approved the exact command, arguments, working directory, and side effects.
- Preserve accession IDs, DOIs, PMIDs, PMCID, versions, timestamps, file paths, command lines, and URLs in final reports.
- Never print API tokens, passwords, bearer headers, cookies, SSH keys, or session secrets.
