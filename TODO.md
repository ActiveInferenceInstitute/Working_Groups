# TODO — Working_Groups

Owner-facing follow-ups for the Active Inference Institute Working Groups
repository. Only verified items are listed. Nothing here is a build or runtime
blocker: the repository is documents and published paper artifacts.

## Documentation gaps

Track [issue 25](https://github.com/ActiveInferenceInstitute/Working_Groups/issues/25)
against the [provisional Charter requirements](docs/README.md#before-ratification).

- [ ] Obtain the authorised **Domain Working Group Charter Template** for
      §10.3. Publish the version, date and stable URL with its approval record.
- [ ] Obtain the AII Board’s adoption record for **AII-POL-IP-001** and the
      adopted text. Publish the dated, versioned policy at a stable URL before
      the vote. Check the §8.1 IP Contribution Agreement against it.
- [ ] Record which adopted policy version members were notified of, when
      written notice was sent, and the vote date. Verify at least 30 days
      between notice and vote under §8.5. Keep recipient details private.
- [ ] Once published, link both documents from the Charter, repository README
      and documentation index. Follow the Charter change process and update
      its version and cross-references together.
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
