# Coordinating the Field

This is a Template-renderable source edition of the full CC BY 4.0 position paper. The published PDF, DOCX and EPUB in [`paper/`](../../paper/README.md) remain unchanged.

Transcribed from the published Word edition, version 1.0.0, [Published Working Paper on Zenodo](https://doi.org/10.5281/zenodo.23066904). This edition regenerates pagination and omits the original fixed-page contents list. Wide tables are presented as labeled row records. The living Charter and Procedures retain their own governance versions.

The numbered Markdown sections assemble in filename order. `config.yaml` defines
publication metadata and PDF output. `preamble.md` supplies LaTeX configuration.

The published paper’s [formatted bibliography](99_references.md) is the final
numbered section. It lists the works cited in the footnotes in Chicago
notes-bibliography style. To cite *Coordinating the Field* itself, use the
single `ober2026` record in [`references.bib`](references.bib). That file
contains no BibTeX records for the works in the formatted bibliography.

## Render and verify

From the root of a clean source checkout, with Git, uv, Pandoc, XeLaTeX, BibTeX,
and the [Template LaTeX dependencies](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/guides/startup-and-setup.md):

```bash
source_checkout="$(pwd -P)"
slug="$(basename "$source_checkout")"
renderer_checkout="$(mktemp -d)/template"
git init -q "$renderer_checkout"
git -C "$renderer_checkout" remote add origin https://github.com/docxology/template.git
git -C "$renderer_checkout" fetch --depth=1 --filter=blob:none origin 87704feae0a4490ef7dad9c931d268e8c30273c2
git -C "$renderer_checkout" sparse-checkout set docs infrastructure scripts
git -C "$renderer_checkout" checkout --detach FETCH_HEAD
cd "$renderer_checkout"
uv sync --locked --no-dev
mkdir -p projects/working
ln -s "$source_checkout" "projects/working/$slug"
uv run --no-sync python scripts/pipeline/stage_03_render.py --project "working/$slug"
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project "working/$slug"
```

Read the assembled PDF at `output/pdf/${slug}_combined.pdf` in the source checkout.
Its validation report and source-bound provenance receipt are in `output/reports/`.
The build writes generated artifacts under `output/`. Use a disposable source
checkout if the project is already using that directory for other output.
