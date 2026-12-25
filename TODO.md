# TODO — Working_Groups

Owner-facing follow-ups for the Active Inference Institute Working Groups
repository. Only verified items are listed. Nothing here is a build or runtime
blocker: the repository is documents and published paper artifacts.

## Documentation gaps

- [ ] Publish the **Domain Working Group Charter Template** referenced by Charter
      §10.3. It is currently announced as forthcoming in the README.
- [ ] Publish the **AII Intellectual Property Policy, AII-POL-IP-001** referenced
      by Charter §8.5 (to be adopted by the AII Board before final ratification).
- [x] Record the 19 December 2026 revision to the [provisional Charter](docs/governance/working_group_charter.md#article-iii-membership).
      Version 1.0.2 sets both membership floors at three.
- [ ] Record any further changes to the [founding documents](docs/) as they occur.

## Known defects

- None verified. Document-internal cross-references (`Charter`,
  `Operating Procedures`, `Predecessor Documents`) resolve within `docs/`.

## Environment prerequisites

- None. There is no build, packaging, or test suite. Reading the repository
  requires only a Markdown viewer and, for the paper artifacts, a PDF/DOCX/EPUB
  reader. The offline Markdown link check needs only Python 3.

## Owner decisions

- [x] Adopt the Charter at the Charter Development Session (12–13 November
      2026): provisionally adopted on 13 November 2026.
- [x] Record the Operating Procedures' status after the session: provisionally
      adopted on 13 November 2026.
- [ ] Record which groups were constituted and the interim officers (TBD).
- [x] Record the Phase 2 ratification deadline: 11 February 2027.
- [ ] Record the Phase 2 ratification outcome (pending).
- [x] Add an offline Markdown link and anchor check:
      [`scripts/check_markdown_links.py`](scripts/check_markdown_links.py) runs in
      CI through [`.github/workflows/markdown-links.yml`](.github/workflows/markdown-links.yml).
- [ ] Appoint the non-voting AII Liaison required by the Charter once groups are
      constituted.
- [ ] Decide the eventual home of the adopted governance documents if they move
      beyond this repository.
