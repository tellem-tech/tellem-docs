# [Tellem](https://tellem.tech) documentation

Public documentation for store owners and customers: [Russian](https://docs.tellem.tech/) ·
[English](https://docs.tellem.tech/en/).

[AGENTS.md](AGENTS.md) holds the writing, translation and public-repository rules.

## Structure

- [mkdocs.yml](mkdocs.yml): languages, navigation with its translations, and redirects.
- [docs/](docs/): Russian pages (`page.md`) with their English translations (`page.en.md`);
  `docs/media/` holds images and GIFs.
- [docs/legal/](docs/legal/): current legal documents and their translations.
- [.agents/skills/](.agents/skills/): the editing and verification skills for coding agents.

## Local development

Use the Python version from the [workflow](.github/workflows/mkdocs-deploy.yml) in an activated virtual environment. The
tests also need Node.js.

```sh
python -m pip install -r requirements.txt
python -m mkdocs serve
```

The English version is served under `/en/`. Before you submit a change, run the checks that CI runs. CI also builds the
link preview cards, which are off in local builds:

```sh
python -m unittest discover -s tests -v
python -m mkdocs build --strict
```

## Screenshots and GIFs

Capture the real interface with demo data. The team's capture tool is not public; ask a team member for access.

For an English variant of an image add `name.en.png` or `name.en.gif` and use that name in the English page. The
localization plugin publishes it under `/en/media/` without the `.en` suffix, so check the URL in the built site.

To rebuild the home-page wordmark, install ffmpeg and pass the checkout of the capture tool, whose Playwright the script
uses. Then copy the results from the output folder to `docs/media/`:

```sh
node scripts/render-wordmark.mjs --workshop <capture-tool-checkout> --output site/wordmark-rebuild
```

## Publication

A push to `master` publishes the whole site to GitHub Pages, legal documents included, once the tests and the strict
build pass. Push only changes that are ready for the public.
