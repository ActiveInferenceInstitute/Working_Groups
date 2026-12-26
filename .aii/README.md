# .aii — InstituteOS sidecar

This folder is the committed InstituteOS sidecar for **`ActiveInferenceInstitute/Working_Groups`**.
It records curated institutional metadata that the GitHub
API cannot provide — identity, category, maturity, ecosystem relations, key artifacts,
provenance, and portable tasks — so InstituteOS can federate a unified view across
Institute repositories without touching this project's own content. The schema is
`aii-sidecar/v1`.

## Contents

| File | Purpose |
| --- | --- |
| [`config.yaml`](config.yaml) | Machine-readable metadata; the single source of truth. |
| [`readiness.json`](readiness.json) | Declared tier, baseline commit, and waivers for the AII readiness standard. |
| [`docs/`](docs/README.md) | Sidecar documents: the [`README.md`](docs/README.md) · [`AGENTS.md`](docs/AGENTS.md) folder guides, and [`INTEGRATION.md`](docs/INTEGRATION.md) — how this repository is federated, validated, and operated through InstituteOS. |
| [`README.md`](README.md) · [`AGENTS.md`](AGENTS.md) | Human and agent guidance for this folder. |

## Repository profile

| Field | Value |
| --- | --- |
| Repository | `ActiveInferenceInstitute/Working_Groups` |
| Category | `governance` |
| Status | `active` |
| Maturity | `wip` |
| License | `CC-BY-4.0` |
| Default branch | `main` |
| Homepage | <https://activeinference.institute/working-groups/> |
| Tags | `governance`, `working-groups`, `charter`, `roadmapping` |

## Capabilities

- documentation
- governance-documents
- citation
- doi
- agent-skills

## Portable tasks

| Task | Command | Working directory | Description |
| --- | --- | --- | --- |
| `docs` | `ls docs` | `.` | List documentation. |
| `inventory` | `git ls-files` | `.` | List tracked documents and paper artifacts. |
| `links` | `python3 scripts/check_markdown_links.py` | `.` | Check relative Markdown links and heading anchors offline. |

## Links

- **github:** <https://github.com/ActiveInferenceInstitute/Working_Groups>
- **website:** <https://www.activeinference.org>

## Validate

The authoritative validator ships in the private `aii-platform` kernel:

```bash
python -m aii_platform.aii_sidecar.validate <repo> --completeness
python -m aii_platform.aii_sidecar docs <repo> --overwrite
python -m aii_platform.aii_sidecar.run <repo> --list
```

If the private environment is unavailable, review `config.yaml` as plain YAML and
check that every declared path exists in the repository.
