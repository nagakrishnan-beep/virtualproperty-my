# VirtualProperty.my — Publish and Monitor Runbook

Instructions for an assistant (for example ChatGPT with browsing or agent mode) or a person, to publish the latest release of https://virtualproperty.my and keep watch on it. Follow the steps in order. Stop and ask the site owner (Naga) whenever a step says **Ask first**.

## Ground rules

- **Never delete** anything in Hostinger's `public_html` except the files listed in Step 3. These folders hold live 3D tours the site links to and must stay: `360tour/`, `gamuda/`, `la-casa-lunas/`, `D_Halona/`, `acacia/`, `gamudamonarc-type-f-phase6/`, and any other folder that is not in the release zip.
- **Never type or ask for passwords in a chat.** The owner signs in to GitHub, Hostinger and Google Search Console themselves.
- **Never edit the site's files directly on Hostinger.** All changes go through GitHub (`main` branch) so the next release doesn't overwrite them.
- If anything looks different from what this runbook describes, stop and report what you see.

## Key facts

| Item | Value |
|---|---|
| Live site | https://virtualproperty.my |
| Code | https://github.com/nagakrishnan-beep/virtualproperty-my (branch `main`) |
| Hosting | Hostinger, website `virtualproperty.my`, folder `public_html` |
| Build pipeline | GitHub Actions → "Deploy to Hostinger" (builds on every push to `main`) |
| Daily check | GitHub Actions → "Monitor live site" (09:17 Malaysia time) |
| Search Console | https://search.google.com/search-console?resource_id=sc-domain:virtualproperty.my |
| Out of scope | `studio.virtualproperty.my`, `pnb.virtualproperty.my`, `tours.virtualproperty.my` (separate sites) |

---

## Part A — Publish the latest release

### Step 1. Get the release files from GitHub

1. Open https://github.com/nagakrishnan-beep/virtualproperty-my/actions/workflows/deploy-hostinger.yml
2. Click the newest run with a **green tick** on branch `main`. If the newest run is red, stop and report its error.
3. Scroll to **Artifacts** at the bottom of the run page and download **virtualproperty-hostinger**. It downloads as `virtualproperty-hostinger.zip`.
4. Check the zip (unzip it on the computer, or list its contents). It must contain, at the top level:
   - `index.html`, `404.html`, `.htaccess`, `llms.txt`, `pricing.md`, `robots.txt`, `sitemap.xml`
   - folders `static/`, `insights/`, `virtual-site-visits/`, `property-sales-technology-trends/`, `property-agent-technology/`, `contact/`, `privacy-policy/`, `terms-conditions/`
   - If `.htaccess` is missing, stop: the release is incomplete.

### Step 2. Back up the current site (Ask first if unsure)

1. In Hostinger hPanel → **Websites** → `virtualproperty.my` → **Files → File Manager**, open `public_html`.
2. Select the files and folders listed in Step 3 and use **Compress** to make `backup-YYYY-MM-DD.zip` inside `public_html`, or download them.

### Step 3. Replace the release files

1. In `public_html`, delete **only** the files and folders whose names also appear at the top level of the release zip, except `.htaccess` (it gets overwritten in the next step). Today that list is:
   `index.html`, `404.html`, `asset-manifest.json`, `manifest.json`, `robots.txt`, `sitemap.xml`, `llms.txt`, `pricing.md`, `favicon.ico`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `og-image.jpg`, `vp-icon-64.png`, `vp-icon.png`, `vp-logo-2026.png`, `vp-logo.png`, and the folders `static/`, `assets/`, `experiences/`, `insights/`, `virtual-site-visits/`, `property-sales-technology-trends/`, `property-agent-technology/`, `contact/`, `privacy-policy/`, `terms-conditions/`.
   **Keep** every other folder (the tours) untouched.
2. Click **Upload**, choose `virtualproperty-hostinger.zip`, then right-click it → **Extract** into `public_html` (not into a sub-folder). Allow it to overwrite `.htaccess`.
3. Delete `virtualproperty-hostinger.zip` from `public_html` after extracting.
4. **Check `.htaccess` landed.** Hostinger sometimes skips dot-files when extracting. In File Manager, turn on "Show hidden files" and open `public_html/.htaccess`. It must contain the line `RewriteRule ^(godbc|97srzx|twm889l|mqfkgx0r|bae-poop|xEdfQaX)`. If it's missing or old, open `.htaccess` from the downloaded zip in a text editor, copy its contents, and paste them into `public_html/.htaccess` in File Manager.

### Step 4. Verify the release is live

Run the daily check by hand: GitHub → Actions → **Monitor live site** → **Run workflow** → `main` → **Run workflow**. Wait about 1 minute. All lines must say `OK`.

If you can't use GitHub Actions, check these in a browser (private window):

| URL | Expected |
|---|---|
| https://virtualproperty.my/ | Loads. "Who We Help" lists Sales Galleries, REITs & Asset Owners, Facilities & Strata. No Hospitality, Event Venues or Tourism |
| https://virtualproperty.my/llms.txt | Text file starting `# VirtualProperty.my` |
| https://virtualproperty.my/pricing.md | Text file starting `# Pricing — VirtualProperty.my` |
| https://virtualproperty.my/property-city/selangor/ | "Gone" / error 410 |
| https://virtualproperty.my/360tour/royallexis/ | The Royal Lexis tour loads |
| https://virtualproperty.my/some-random-page/ | The site's own 404 page |

If the tour page fails, a tour folder was deleted: restore it from the backup in Step 2 immediately.

### Step 5. Tell Google

In Search Console (owner signs in):

1. **URL Inspection** (top search bar) → `https://virtualproperty.my/` → **Request indexing**.
2. **Sitemaps** → confirm `https://virtualproperty.my/sitemap.xml` is listed; if not, add it and **Submit**.
3. **Indexing → Pages** → click **Not found (404)** → **Validate fix**. Do the same for **Soft 404** and **Server error (5xx)** if they relate to `virtualproperty.my` (not `pnb.` or `tours.`).

### Step 6. Report

Reply to the owner with: date and time published, the GitHub run used (link), the Monitor result (all OK, or which lines failed), and which Search Console actions you took.

---

## Part B — Monitor (weekly, Monday)

### B1. Daily check results

Open https://github.com/nagakrishnan-beep/virtualproperty-my/actions/workflows/monitor.yml. Any red run in the past week: open it, copy the `FAIL` lines, and report them. Common causes:

| FAIL line | Likely cause | Fix |
|---|---|---|
| `/` or several pages not 200 | Site down or Hostinger issue | Check Hostinger status, report to owner |
| `/llms.txt` or `/pricing.md` not 200, or "homepage copy is old" | Latest release not uploaded | Do Part A |
| 410 checks return 200 or 404 | `.htaccess` missing or old | Part A, Step 3.4 |
| `/360tour/royallexis/` not 200 | Tour folder deleted | Restore from backup, report |
| `custom 404 not working` | `404.html` or `.htaccess` missing | Part A, Step 3 |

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

- Don't change GitHub secrets, workflow files or `.htaccess` content; report instead.
- Don't merge pull requests unless the owner asks.
- Don't remove URLs with Search Console's **Removals** tool unless the owner asks.
- Don't work on `studio.virtualproperty.my`.
