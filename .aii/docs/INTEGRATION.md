# InstituteOS integration — Working_Groups

## Identity

| Field | Value |
| --- | --- |
| Repository | `ActiveInferenceInstitute/Working_Groups` |
| Affiliation | `institute` |
| Category | `governance` |
| Status | `active` |
| Maturity | `wip` |
| Steward | Active Inference Institute |
| Default branch | `main` |
| Current release | — |
| License | `CC-BY-4.0` |
| Citation | Active Inference Institute — Working_Groups. |

## Federation

| Setting | Value |
| --- | --- |
| Dashboard mode | `repos` |
| Analytics | `true` |
| Dashboard | `true` |
| Sync policy | `pull` |
| Registries | — |
| Tags | governance, working-groups, charter, roadmapping |

## Ecosystem relations

| Repository | Relation | Note |
| --- | --- | --- |
| `ActiveInferenceInstitute/InstituteOS` | `referenced-by` | Federated via the InstituteOS .aii manifest. |
| `ActiveInferenceInstitute/Active_Inference_Ontology` | `references` | Listed as a starting point for the proposed Field Working Group's terminology work; no ontology content is vendored here. |
| `ActiveInferenceInstitute/ActiveInferenceJournal` | `references` | The repository's position paper was published in the Active Inference Journal. |
| `ActiveInferenceInstitute/pymdp` | `references` | Named in the proposed Field Working Group's terminology comparison set; this repository carries no pymdp code or dependency. |

## Key artifacts

| Path | Kind | Description |
| --- | --- | --- |
| `README.md` | `doc` | Repository overview. |
| `LICENSE` | `doc` | License. |
| `AGENTS.md` | `doc` | Agent guidance. |
| `CONTRIBUTING.md` | `doc` | How to comment, propose text changes, and express interest in a group. |
| `TODO.md` | `doc` | Owner-facing documentation gaps, defects, and decisions. |
| `CITATION.cff` | `citation` | Machine-readable citation metadata. |
| `docs` | `doc` | Documentation tree. |
| `skills` | `doc` | Portable agent skill bundle. |
| `paper` | `publication` | Published paper artifacts. |
| `scripts/check_markdown_links.py` | `tool` | Offline Markdown link and anchor check run in CI. |
| `.github/workflows/markdown-links.yml` | `code` | CI workflow running the Markdown link check on pushes and pull requests. |

## Portable tasks

| Task | Command | Working directory | Description |
| --- | --- | --- | --- |
| `docs` | `ls docs` | `.` | List documentation. |
| `inventory` | `git ls-files` | `.` | List tracked documents and paper artifacts. |
| `links` | `python3 scripts/check_markdown_links.py` | `.` | Check relative Markdown links and heading anchors offline. |

## Validation

```bash
python -m aii_platform.aii_sidecar.validate <repo> --completeness
python -m aii_platform.aii_sidecar docs <repo> --overwrite
python -m aii_platform.aii_sidecar.run <repo> --list
```

The sidecar is valid when `validate` prints `OK` and reports no missing artifact,
manifest, link, or declared-doc path. Completeness is a curation target, not a
runtime requirement.

## Data boundary

This sidecar carries metadata only. It does not grant execution permission, does not
replace the repository's own documentation, and must not be used to move private
content into a public repository. Task execution is limited to trusted checkouts.
