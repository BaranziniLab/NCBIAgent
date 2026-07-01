# NCBIAgent

MCP access to NCBI E-utilities, GEO, SRA metadata, and sequence/database lookup endpoints for reproducible biomedical data discovery.

This repository is a BioRouter `.brxt` extension following the same root-manifest, Python-package, and bundled-skill convention used by `SPOKEAgent` and `UCSFOMOPAgent`.

## Tools

- `get_ncbiagent_status`: show configured environment, API targets, and local command availability without revealing secrets.
- `list_ncbiagent_api_targets`: list named external API bases.
- `call_ncbiagent_api`: call a guarded API endpoint; write-capable HTTP methods require `allow_mutation=true`.
- `plan_ncbiagent_command`: inspect whether a local command is allowlisted and what approval is needed.
- `run_ncbiagent_command`: run an allowlisted command without shell expansion after explicit `allow_execute=true` approval.
- `summarize_ncbiagent_resource`: summarize a JSON payload or export while preserving provenance fields.

## Configuration

| Variable | Required | Secret | Purpose |
|---|---:|---:|---|
| `NCBI_EMAIL` | false | false | Contact email for NCBI E-utilities requests |
| `NCBI_API_KEY` | false | true | Optional NCBI API key for higher rate limits |
| `NCBI_LOG_LEVEL` | false | false | Logging level |


## Build

```bash
uv sync
scripts/build_brxt.sh
```

The bundle is written to `dist/ncbiagent.brxt`.

## Install in BioRouter

```bash
biorouter extension install dist/ncbiagent.brxt
```

## License

Apache-2.0. See `LICENSE`.
