# Deployment — docs root vs. docs hub (read before deploying)

`docs.zqmlabs.com` is a **hub composite**: this repo (`ZQM-Labs/docs`) is
only the root, and 11 Labs cookbook sections are copied in by the hub
builder before the combined tree is direct-uploaded to Cloudflare Pages
project `docs`. The live `/version.json` is the hub manifest (section
pins); this root build emits `/root-version.json` instead so it can never
clobber that manifest.

## Reproducible root build

```sh
python -m pip install -r requirements.txt   # pinned mkdocs + mkdocs-material
mkdocs build --strict                       # output: site/
python scripts/write_root_version.py site   # adds site/root-version.json
```

Identical source produces byte-identical `site/` output (verified
2027-01-01, two consecutive strict builds).

## What must NOT happen

Do **not** deploy this root `site/` alone to the `docs` Pages project: it
replaces the whole production deployment and wipes the 11 hub sections
until the hub builder re-uploads the composite. This happened on
2026-12-31: the old `docs-ci.yml` deploy job auto-deployed root-only on
every push to `main` (secret `CLOUDFLARE_API_TOKEN` is configured, run
succeeded), and the hub composite had to be restored 2027-01-01. The
deploy job is therefore manual-only and requires explicitly confirming
the root-only overwrite input; merging to `main` build-verifies only.

Normal publication path: merge root changes to `main`, then the hub
builder rebuilds the composite (root at the new HEAD + section pins) and
direct-uploads it with a recorded commit message. Root-only emergency
upload, only when the hub sections are intentionally being retired:

```sh
npx wrangler pages deploy site \
  --project-name=docs \
  --branch=main \
  --commit-hash=$(git rev-parse HEAD) \
  --commit-message="docs root-only $(git rev-parse --short HEAD)"
```

Never upload with an empty `--commit-hash`; provenance is the point.
