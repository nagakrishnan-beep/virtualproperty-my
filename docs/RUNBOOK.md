# VirtualProperty.my — Publish and Monitor Runbook

Instructions for an assistant (for example ChatGPT with browsing or agent mode) or a person, to keep watch on https://virtualproperty.my and step in when something breaks. Publishing is automatic: every change merged into `main` on GitHub is built and uploaded to Hostinger by GitHub Actions. Stop and ask the site owner (Naga) whenever a step says **Ask first**.

## Ground rules

- **Never delete** anything in Hostinger's `public_html` except the files listed in Part A3, and only during a manual fallback. These folders hold live 3D tours the site links to and must stay: `360tour/`, `gamuda/`, `la-casa-lunas/`, `D_Halona/`, `acacia/`, `gamudamonarc-type-f-phase6/`, and any other folder that is not in the release zip.
- **Never type or ask for passwords in a chat.** The owner signs in to GitHub, Hostinger and Google Search Console themselves.
- **Never edit the site's files directly on Hostinger.** All changes go through GitHub (`main` branch) so the next release doesn't overwrite them.
- If anything looks different from what this runbook describes, stop and report what you see.

## Key facts

| Item | Value |
|---|---|
| Live site | https://virtualproperty.my |
| Code | https://github.com/nagakrishnan-beep/virtualproperty-my (branch `main`) |
| Hosting | Hostinger, website `virtualproperty.my`, folder `public_html` |
| Publishing | Automatic. GitHub Actions → "Deploy to Hostinger" builds and uploads over SFTP on every push to `main` (job `deploy`, switched on by the repository variable `AUTO_DEPLOY` = `true`) |
| Daily check | GitHub Actions → "Monitor live site" (09:17 Malaysia time) |
| Search Console | https://search.google.com/search-console?resource_id=sc-domain:virtualproperty.my |
| Out of scope | `studio.virtualproperty.my`, `pnb.virtualproperty.my`, `tours.virtualproperty.my` (separate sites) |

---

## Part A — Publishing

### A1. How a release goes live (no action needed)

1. A change is merged into `main` (by the owner, or a pull request the owner approves).
2. GitHub Actions runs **Deploy to Hostinger**: job `build` builds the site, job `deploy` uploads it to `public_html` over SFTP and then runs the live checks (`scripts/check-live.sh`).
3. A green tick on both jobs means the release is live and checked. Nothing else to do except Step A4.

### A2. If a deploy run is red

Open https://github.com/nagakrishnan-beep/virtualproperty-my/actions/workflows/deploy-hostinger.yml, click the red run, and find the failed step.

| Failed step | Likely cause | What to do |
|---|---|---|
| `build` → Install or Build | Code or dependency error | Report the error lines to the owner. Don't upload anything |
| `deploy` → Upload to Hostinger (SFTP), "Cannot reach SSH port" | SSH Access switched off in hPanel, or Hostinger outage | **Ask first**, then the owner checks hPanel → Advanced → SSH Access |
| `deploy` → "fingerprint did not match" | Hostinger changed the server's SSH key, or a connection problem | **Ask first.** Don't change the pinned fingerprint without the owner comparing it with hPanel → SSH Access |
| `deploy` → login error | SSH password changed in hPanel | Owner updates the `SSH_PASSWORD` secret in GitHub, then re-runs the job |
| `deploy` → Check the live site | Upload worked but a check failed | Copy the `FAIL` lines and use the table in Part B1 |

To retry after a fix: open the run → **Re-run jobs** → **Re-run failed jobs**.

If the deploy can't be fixed the same day and a release must go out, use A3.

### A3. Manual fallback: upload by hand (Ask first)

Only when automatic deploys are broken.

1. On the latest **green** `build` run, scroll to **Artifacts** and download **virtualproperty-hostinger** (`virtualproperty-hostinger.zip`). It must contain `.htaccess`, `index.html`, `llms.txt` and `pricing.md` at the top level; if `.htaccess` is missing, stop.

**A3.1 Back up** (Ask first if unsure)

1. In Hostinger hPanel → **Websites** → `virtualproperty.my` → **Files → File Manager**, open `public_html`.
2. Select the files and folders listed in A3.2 and use **Compress** to make `backup-YYYY-MM-DD.zip` inside `public_html`, or download them.

**A3.2 Replace the release files**

1. In `public_html`, delete **only** the files and folders whose names also appear at the top level of the release zip, except `.htaccess` (it gets overwritten in the next step). Today that list is:
   `index.html`, `404.html`, `asset-manifest.json`, `manifest.json`, `robots.txt`, `sitemap.xml`, `llms.txt`, `pricing.md`, `favicon.ico`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `og-image.jpg`, `vp-icon-64.png`, `vp-icon.png`, `vp-logo-2026.png`, `vp-logo.png`, and the folders `static/`, `assets/`, `experiences/`, `insights/`, `virtual-site-visits/`, `property-sales-technology-trends/`, `property-agent-technology/`, `contact/`, `privacy-policy/`, `terms-conditions/`.
   **Keep** every other folder (the tours) untouched.
2. Click **Upload**, choose `virtualproperty-hostinger.zip`, then right-click it → **Extract** into `public_html` (not into a sub-folder). Allow it to overwrite `.htaccess`.
3. Delete `virtualproperty-hostinger.zip` from `public_html` after extracting.
4. **Check `.htaccess` landed.** Hostinger sometimes skips dot-files when extracting. In File Manager, turn on "Show hidden files" and open `public_html/.htaccess`. It must contain the line `RewriteRule ^(godbc|97srzx|twm889l|mqfkgx0r|bae-poop|xEdfQaX)`. If it's missing or old, open `.htaccess` from the downloaded zip in a text editor, copy its contents, and paste them into `public_html/.htaccess` in File Manager.


### A4. After a release: verify and tell Google

1. The deploy's own check already ran. To re-check any time: Actions → **Monitor live site** → **Run workflow** → `main`. All lines must say `OK`.
2. If you can't use GitHub Actions, check in a private browser window:

| URL | Expected |
|---|---|
| https://virtualproperty.my/ | Loads, and shows the latest copy |
| https://virtualproperty.my/llms.txt | Text file starting `# VirtualProperty.my` |
| https://virtualproperty.my/property-city/selangor/ | "Gone" / error 410 |
| https://virtualproperty.my/360tour/royallexis/ | The Royal Lexis tour loads |
| https://virtualproperty.my/some-random-page/ | The site's own 404 page |

3. If the release changed page text, in Search Console: **URL Inspection** → the changed page's URL → **Request indexing**. If it added or removed pages, also check **Sitemaps** shows `https://virtualproperty.my/sitemap.xml` as Success.
4. Report to the owner: when it went live, the run link, and the check result.

---

## Part B — Monitor (weekly, Monday)

### B1. Daily check results

Open https://github.com/nagakrishnan-beep/virtualproperty-my/actions/workflows/monitor.yml. Any red run in the past week: open it, copy the `FAIL` lines, and report them. Common causes:

| FAIL line | Likely cause | Fix |
|---|---|---|
| `/` or several pages not 200 | Site down or Hostinger issue | Check Hostinger status, report to owner |
| `/llms.txt` or `/pricing.md` not 200, or "homepage copy is old" | Latest release not uploaded | Check the latest Deploy run (Part A2) |
| 410 checks return 200 or 404 | `.htaccess` missing or old | Check the latest Deploy run (Part A2); if it was green, **Ask first** and see A3.2 step 4 |
| `/360tour/royallexis/` not 200 | Tour folder deleted | Restore from backup, report |
| `custom 404 not working` | `404.html` or `.htaccess` missing | Check the latest Deploy run (Part A2) |

### B2. Search Console

1. **Indexing → Pages**: note *Indexed* and *Not indexed* counts and compare with last week. Expected direction: *Not found (404)* falls over a few weeks as Google re-crawls the 410 URLs. Ignore URLs on `pnb.`, `tours.` and `studio.` subdomains unless asked.
2. Any **new** reason in the "Why pages aren't indexed" table for a `virtualproperty.my` URL (not a subdomain): open it, list the URLs, report them.
3. **Security & Manual actions**: both must say "No issues detected". If not, **report immediately**.
4. **Performance → Search results**, last 28 days vs previous: total clicks, impressions, top 10 queries, top 5 pages.

### B3. Weekly report to the owner (keep it short)

```
VirtualProperty.my — week of <date>
Live checks: <all OK / list FAILs>
Indexed: <n> (last week <n>)   Not indexed: <n> (last week <n>)
New indexing issues: <none / list>
Security / manual actions: <none / details>
Search (28 days): <clicks> clicks, <impressions> impressions; top queries: <...>
Action needed from owner: <none / list>
```

---

## What not to touch

- Don't change GitHub secrets, variables (including `AUTO_DEPLOY`), workflow files or `.htaccess` content; report instead.
- Don't merge pull requests unless the owner asks.
- Don't remove URLs with Search Console's **Removals** tool unless the owner asks.
- Don't work on `studio.virtualproperty.my`.
