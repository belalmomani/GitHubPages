# Zunivo website (GitHub Pages)

Static, bilingual (Arabic/English) company site for the Zunivo app. No build step.

## Publish
1. Copy the whole `zunivo` folder into the repo `belalmomani/GitHubPages` (it stays in its own subfolder, so your other sites are not mixed up), commit, push.
2. GitHub > repo > Settings > Pages > Source: *Deploy from a branch* > `main` / `(root)` (skip if already enabled).
3. The site will be at `https://belalmomani.github.io/GitHubPages/zunivo/`.
   - Privacy policy URL for Play Console: `.../GitHubPages/zunivo/privacy.html`
   - Account-deletion URL for Play Console: `.../GitHubPages/zunivo/delete-account.html`
All links inside are relative, so the site works from any folder name.

## Admin page (`/admin/`)
It is NOT linked from the site and is `noindex`, but a static site cannot hide a page or protect a password in its own code:
anything in the repo is public. **Never put the admin password in any file here.**
Real protection = Supabase login + database rules:
1. Supabase > Authentication > Users > add your admin email with your admin password (set it in the dashboard).
2. Run in the SQL editor (reports then readable only by that signed-in email):
   `create policy "admin reads reports" on public.copyright_reports for select using ((auth.jwt()->>'email') = 'YOUR_ADMIN_EMAIL');`
3. Put the Supabase URL and the **anon** key (never service_role) in `admin/config.js`.
Until step 3 the admin page shows "Not configured".

## Edit
Text lives in the HTML files (each text has an `en` and an `ar` version). Replace `assets/img/*.png` with real screenshots when the app is built.
