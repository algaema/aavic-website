# Handover: AAVic website sample

Prepared 23 December 2026.

## Current state

**Working and tested locally**

- 16 pages in each language, with a switch between them on every page
- News and event list with filters, photo collection by year, full-screen photo viewer
- Committee, about, join and contact, and archive pages
- Layout on desktop and phone; all internal links
- The photo location check (it rejects a test photo carrying GPS data)
- The editing form's settings, which pass Sveltia CMS's own validation file; its sign-in screen loads

**Not tested yet**

- Signing in, publishing a post and uploading photos through the form
- Whether the form strips location data from photos
- The GitHub publishing workflow

**Not built yet:** automatic translation, album import from the old site, the monthly link check.

## First prompt for Claude Code

Unzip the folder, open Claude Code inside it, and paste:

> Read CLAUDE.md and HANDOVER.md. Build the site locally and confirm there are no warnings. Then help me complete steps 1 to 3 in HANDOVER.md. Show me the repository name and settings, and wait for my yes, before you create anything on GitHub.

## Set up

### 1. Create the repository

Use a GitHub organisation owned by the Association if there is one. A personal account is fine for the sample; the repository can be transferred later.

```bash
git init -b main
git add .
git commit -m "Sample website"
gh repo create OWNER/aavic-website --public --source=. --push
```

### 2. Turn on GitHub Pages

In the repository: **Settings > Pages > Source > GitHub Actions**. Then open **Actions**, choose **Build and publish**, and run it. The address will be `https://OWNER.github.io/aavic-website/`.

The sample asks search engines not to list it. That stops when `sample = false` is set in `hugo.toml`.

### 3. Try the editing form

1. In `static/admin/config.yml`, replace `OWNER/aavic-website` with the real name and push.
2. Open `https://OWNER.github.io/aavic-website/admin/`.
3. Choose **Sign In Using Access Token** and follow the link to create one. Limit it to this repository, with read and write access to Contents.

The token is kept in that browser. Do not share it, paste it into a chat, or commit it.

You can also try the form with no GitHub account: run `hugo server`, open `/admin/` in Chrome or Edge, and choose **Work with Local Repository**.

### 4. Proper sign-in for committee members (before real use)

Tokens are fine for one tester, not for a committee. Choose one:

- **GitHub sign-in:** deploy the free Sveltia CMS Authenticator to Cloudflare Workers, register a GitHub App, and set `base_url` in `config.yml`. Each editor needs a GitHub account with write access.
- **Username and password:** Sveltia's documentation also describes a sign-in service, "Sveltia CMS Additions", for editors without GitHub accounts. Its cost and terms have not been checked.

Guide: https://sveltiacms.app/en/docs/backends/github

## Tasks for Claude Code, in order

| # | Task | Done when |
|---|---|---|
| 1 | Publish the sample (steps 1 to 3) | The site opens at the GitHub address in both languages |
| 2 | Test the form: publish an event with 20 phone photos, from a phone | Post and photos appear; downloaded photos have no GPS data and are at most 1600 px |
| 3 | Automatic translation: fill a missing language using Google Cloud Translation, with the key in GitHub Secrets and a glossary for names, and set `machine_translated: true` | A one-language post appears in both, labelled; existing human text is never overwritten |
| 4 | Import a test batch of 3 old albums | Titles, dates and photo counts match the old site |
| 5 | Import all albums into a separate `aavic-archive` repository | All 104 listed albums are accounted for |
| 6 | Monthly broken-link check | It opens a GitHub issue when a link fails |

For the old site: albums are listed at `https://www.alumni.cuhk.edu.hk/aavic/photo.htm`. Most were made with jAlbum, with web-size photos in each album's `slides/` folder. Fetch slowly, and get the committee's agreement before republishing photos. **Do not copy `member_list.htm`.**

## Decisions still open

1. Publish a member list? The sample assumes no.
2. Web address, and who owns the accounts
3. Whether CUHK will forward the old address or requires hosting on its server
4. Permission to use the CUHK emblem
5. Who holds the billing card for translation
6. Approval of the privacy wording on the About page
7. Which version of the Rules is current. Do not link to the scan on the old site: it shows an incorporation certificate that no longer applies.

## If a photo must be removed

1. Delete it in the editing form. It leaves the website after the next build.
2. The old copy is still in the repository's history. To remove it fully, the technical maintainer rewrites the history with `git filter-repo`, force-pushes, and asks GitHub Support to clear cached copies.
3. Copies already downloaded or forked by others cannot be recalled.

## Yearly handover, after the AGM

- [ ] Update committee names and term in the editing form
- [ ] Add new editors and remove former ones
- [ ] Confirm two current owners on the GitHub organisation
- [ ] Publish and then delete a test post
- [ ] Check that the email address and Facebook link still work
