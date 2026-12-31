# ZQM Labs Docs — source and deployment workflow for the public game documentation site

Source for [docs.zqmlabs.com](https://docs.zqmlabs.com/) — practical **ZQM Labs game documentation** for playing Wisp's Lost Lanterns, hosting a community scavenger hunt, preparing an event, handling day-of problems, and finding every ZQM Labs documentation site.

## Purpose and scope

The MkDocs source for docs.zqmlabs.com: player guidance, host/event documentation, day-of troubleshooting, and an index of ZQM Labs documentation sites. The repository is both content source and a documented Cloudflare Pages deployment workflow; a successful local build alone does not prove live publication.

## Status

Active, public documentation source. The README's deployment details are operational documentation; this audit has not verified the Cloudflare token or a current successful deployment.

### What is in this repo

- `mkdocs.yml` — site configuration: site name and URL, the Material theme
  with `docs/overrides` as the custom directory, and the full navigation.
- `docs/` — the site pages in Markdown:
  - `index.md` — home page
  - `how-to-play.md`, `faq.md`, `contact.md`, `doc-sites.md` (the index of
    all ZQM Labs doc sites)
  - `hosting/` — the host handbook: hosting a game, choosing a tier,
    before the event, running the event, day-of troubleshooting, safety
    and supervision, and after the event
  - `overrides/main.html` — a Material theme override for Open Graph /
    Twitter-card meta
  - `_headers` — headers shipped with the built site

## Prerequisites

- Python 3.12 and pip for the documented CI build.
- MkDocs Material, installed with `python -m pip install mkdocs-material`.
- Node.js 22 is used by the CI deployment job for the pinned Wrangler action; it is not needed for a local MkDocs preview/build.
- A GitHub Actions secret named `CLOUDFLARE_API_TOKEN` with Cloudflare Pages edit permission is required for the documented automated deployment. The README does not verify that the secret is configured.

## Quickstart

This is a MkDocs site using the Material theme (see `mkdocs.yml`).

Preview locally with live reload:

```sh
mkdocs serve
```

Build the static site (output goes to the standard MkDocs `site/`
directory):

```sh
mkdocs build
```

Check the navigation in `mkdocs.yml` after adding or renaming a page: every
nav entry must point at a page that actually exists under `docs/`.

### Deploy

Source: this repo (`mkdocs.yml`, `docs/`). The live site is Cloudflare Pages
project `docs` (`docs-8ym.pages.dev`), custom domain `docs.zqmlabs.com` —
**direct upload, no native Pages Git build**. CI
(`.github/workflows/docs-ci.yml`) builds with `mkdocs build --strict` on the
self-hosted Linux runners and verifies `site/index.html`. The current workflow
also contains a deploy job: on pushes to `main` and manual dispatch it runs
Wrangler Pages deployment after the strict build, then checks the live
`X-Frame-Options: DENY` header. Pull requests build only. Successful live
publication still depends on the `CLOUDFLARE_API_TOKEN` secret being configured
and the deployment job completing successfully; this README audit did not
verify the secret or a current successful deployment.

Repeatable route:

1. Build: `mkdocs build --strict` (output goes to `site/`).
2. Upload `site/` with `wrangler pages deploy site --project-name=docs`
   (needs a token with Pages:Edit — currently unverified) or by drag-and-drop
   in the Cloudflare dashboard (Pages → `docs` → Create deployment).
3. Verify live: fetch `https://docs.zqmlabs.com/` (200), confirm the changed
   pages are present, and confirm `docs/_headers` took effect (live must
   return `X-Frame-Options: DENY`).

Historical note (2026-11-18): the then-known last deployment was 2026-10-24T16:35Z and the live header was absent. That observation predates the current auto-deploy job and is not a current live-state finding. Check the latest workflow result and the live header before claiming the site is current.

## Examples / Patterns

- **Preview content:** run `mkdocs serve` and review the rendered pages locally.
- **Validate navigation and links:** run `mkdocs build --strict`; keep every `mkdocs.yml` navigation entry aligned with an existing page under `docs/`.
- **Publish:** use the documented Cloudflare Pages deployment workflow only after reviewing the build and confirming the required secret is configured. A local build does not prove live publication.

## Validation

The `docs-ci.yml` workflow builds with `mkdocs build --strict`, verifies `site/index.html`, and, on pushes to main/manual dispatch, attempts Wrangler Pages deployment followed by a live `X-Frame-Options: DENY` check. Pull requests build only. Successful publication still depends on the `CLOUDFLARE_API_TOKEN` secret and deploy-job completion; this README audit did not verify either. A strict local build is not evidence of live deployment.

## Coordinate reference systems and spatial semantics

This repository contains game and event documentation, not a geospatial data-processing interface. It defines no CRS/SRID, coordinate order, geometry model, or spatial measurement semantics. Any route or location claims in published game content must be verified by the content owner and field-validation process; the documentation build does not validate geographic accuracy or physical safety.

## Data provenance and licensing

The repository is the source for its MkDocs pages, navigation, theme overrides, and response-header file. Review the provenance and reuse rights of third-party images, fonts, maps, and embedded materials before publication. Repository licensing is stated in [LICENSE](LICENSE); external dependencies and third-party content retain their own terms.

## Performance and operational limits

The site is generated as static MkDocs output. The documented CI build checks strict MkDocs warnings and verifies that `site/index.html` exists; the deployment job checks the live `X-Frame-Options: DENY` header. These checks are not load, accessibility, content-accuracy, route-safety, or cross-device performance benchmarks.

## Security

Keep `CLOUDFLARE_API_TOKEN` in GitHub Actions secrets and never commit it or paste it into deployment logs/issues. The documented live header check expects `X-Frame-Options: DENY`; verify it after publication. Review public documentation for private access codes, participant data, unpublished commercial terms, or internal service details before deploying.

## Relationships

- **Main public site:** [zqmlabs-site](https://github.com/ZQM-Labs/zqmlabs-site) owns the canonical marketing/content source.
- **Game and host guidance:** [quest-player](https://github.com/ZQM-Labs/quest-player), [quest-packs](https://github.com/ZQM-Labs/quest-packs), and [organizer-toolkit](https://github.com/ZQM-Labs/organizer-toolkit) own the corresponding runtime, content, and event operations.
- **Organization front door:** [ZQM-Labs/.github](https://github.com/ZQM-Labs/.github) contains the public organization profile.

## Maintenance

Maintained independently by ZQM Labs. The site uses MkDocs Material and deploys by direct Cloudflare Pages upload rather than a native Pages Git build. Recheck the workflow, Wrangler version, token permissions, custom domain, and response headers after deployment changes. Keep build validation and live publication evidence separate.

## Contributing

Make documentation changes in `docs/` and update `mkdocs.yml` navigation when pages are added, renamed, or removed. Run `mkdocs build --strict` before proposing a change. Keep operational claims, deployment status, safety guidance, and content availability tied to current evidence; do not treat a successful build as proof of live publication or event readiness.

## Contact

Questions about hosting or the docs: see `docs/contact.md` in this repo,
or write to zqmcomputing@gmail.com.

## License

MIT — see `LICENSE`.


## ZQM maintainer workflow

ZQM maintainers and authorized agents must complete an institutional-governance pre-flight before every work unit and a post-flight after every outcome, including research, planning, audits, implementation, no-change, blocked, and deferred work. If required context is unavailable, affected work is blocked. The private institutional source is intentionally not linked from this public repository. Preserve the published contribution guidance; material changes use branches and pull requests. This notice does not authorize merges or deployments.
