# Instructions for Claude Code

Read `HANDOVER.md` first. It has the current state, the next tasks and the open decisions.

## Commands

- Preview: `hugo server`
- Build: `hugo --minify` (must finish with no `WARN` or `ERROR` lines)
- Photo check: `python3 scripts/check_photos.py` (needs Pillow)

## Rules

1. **This repository is public.** Never add member data, the member list, personal emails or phone numbers, passwords or keys. Ask the user if unsure.
2. **Every page has two versions**, `index.en.md` and `index.zh-hant.md`. Change both together. Interface words go in `i18n/en.toml` and `i18n/zh-hant.toml`, not in templates.
3. **Chinese is Traditional, Hong Kong usage**, such as 裹糭, 相片, 電郵. Set `machine_translated: true` on any Chinese or English text that a person has not checked.
4. **Never invent facts** about events, people or the Association. Leave a clearly marked placeholder instead.
5. **Use relative or `relURL` links.** The site may be served from a subfolder (`/aavic-website/` now, possibly `/aavic/` at CUHK).
6. Do not use the CUHK emblem until the committee confirms permission.
7. If a field changes in `static/admin/config.yml`, update the templates and existing content to match.
8. Ask before creating or changing anything outside this folder: repositories, GitHub settings, DNS, or CUHK's server.
9. Keep it plain Hugo with small CSS and JavaScript files. No npm build step: volunteers must be able to maintain this.

## Where things are

| Path | What it holds |
|---|---|
| `content/events/<date-name>/` | One folder per post: both languages and its photos |
| `content/members/` | Member stories |
| `data/*.yaml` | Committee, contact details, home page calendar, archive list |
| `layouts/` | Page templates |
| `assets/css/main.css` | All styling; colours are at the top |
| `static/admin/` | The editing form |
| `.github/workflows/deploy.yml` | Build and publish |

## Design

The purple and gold column is the Association's cloth event banner. Keep it the one strong element, with everything else quiet. Text stays large, because many readers are older. Check changes at 390 px and 1360 px wide, in both languages.
