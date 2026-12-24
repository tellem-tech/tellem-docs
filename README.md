# [Tellem](https://tellem.tech) documentation

Public documentation for store owners and customers: [Russian](https://docs.tellem.tech/) ·
[English](https://docs.tellem.tech/en/).

[AGENTS.md](AGENTS.md) holds the writing, translation and public-repository rules.

## Structure

[Zensical](https://zensical.org) builds each language as a separate site with its own configuration:

- [docs/](docs/) and [mkdocs.yml](mkdocs.yml): Russian pages, navigation, theme and redirects.
- [docs-en/](docs-en/) and [mkdocs.en.yml](mkdocs.en.yml): the English pages under the same paths and what differs from
  the Russian configuration: navigation labels, site texts and folders.
- `media/` in both folders: images and GIFs; `legal/` in both folders: current legal documents.
- [overrides/](overrides/): changes to the theme and the site scripts.
- [.agents/skills/](.agents/skills/): the editing and verification skills for coding agents.

## Local development

Use the Python version from the [workflow](.github/workflows/deploy.yml) in an activated virtual environment. The
tests also need Node.js.

```sh
python -m pip install -r requirements.txt
zensical serve --config-file mkdocs.yml
```

For the English version under `/en/`, wait until the first server is up and run in a second terminal:

```sh
zensical serve --config-file mkdocs.en.yml
```

Open both languages at the address of the first server. After a change in the configuration or in `overrides/`, restart
both servers in the same order.

Before you submit a change, run the checks that CI runs. Build Russian first: its build empties `site/`, the English
pages included. A page that is not committed yet fails the strict build, because it has no date in Git.

```sh
python -m unittest discover -s tests -v
zensical build --strict --config-file mkdocs.yml
zensical build --strict --config-file mkdocs.en.yml
python scripts/check_site.py
```

## Screenshots and GIFs

Capture the real interface with demo data. The team's capture tool is not public; ask a team member for access.

Put the image with the Russian interface in `docs/media/` and the one with the English interface in `docs-en/media/` under
the same name. If the English page shows the Russian image, add a relative symlink to that file in `docs-en/media/`. Link
single files: a link to a folder is not published.

To rebuild the home-page wordmark, install ffmpeg and pass the checkout of the capture tool, whose Playwright the script
uses. Then copy the results from the output folder to `docs/media/`:

```sh
node scripts/render-wordmark.mjs --workshop <capture-tool-checkout> --output site/wordmark-rebuild
```

## Publication

A push to `master` publishes the whole site to GitHub Pages, legal documents included, once the tests and the strict
build pass. Push only changes that are ready for the public.
