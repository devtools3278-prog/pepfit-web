# PepFit website

Static website for https://pepfit.app, operated by Kabir Kalani. Python 3 is the only build dependency.

## Build and deploy

```sh
python3 scripts/build.py --production
python3 scripts/check.py
```

Cloudflare Pages: build command above, output directory `dist`. The default build also produces the approved public site. Use `python3 scripts/build.py --preview && python3 scripts/check.py --preview` only for a local noindex preview. A preview is not access-controlled. Never deploy it to the public domain. The default build fails unless the production configuration is approved and complete.

Update `site-config.json` for verified service details and store links. The operator expressly approved publishing only Indore, Madhya Pradesh, India, not a street address. The configuration records that choice separately from a full postal address. If a full public postal address is required for a distribution territory, obtain it from the operator before offering the service there. Do not invent legal details or use private credentials.

The operator authorized publishing the submission website on December 21, 2026. The published policies reflect the app privacy handoff and owner-confirmed Free Supabase plan, no PITR, and no affiliates. Standard API/database log retention is documented in [Supabase pricing](https://supabase.com/pricing); [Free plan backup information](https://supabase.com/kb/faqs/platform/free-plan-backups). Support retention is expressed by purpose rather than an unverified fixed term.

Signed mobile build data-flow verification remains a separate release task; the config flag is not a representation of signed-build validation. Confirm actual provider contracts, deployed configuration, deletion behavior and mailbox operation. Check live HTTPS pages after deployment with `python3 scripts/verify_live.py` (requires internet access). The script compares the complete visible page text, titles and legal/footer links against the production build; it detects stale draft deployments even when the source passes validation. Update policies before introducing analytics, crash reporting or new data flows.

## Public routes

/ · /support/ · /privacy/ · /terms/ · /delete-account/ · /consumer-health-privacy/ · /methodology/ · /medical-disclaimer/ · /ai-usage/

The site uses the supplied PepFit vial artwork, not generated mock app screens.

## Deployment handoff

The source of truth is `nndnot-netizen/pepfit-web:main`. The deployment fork `devtools3278-prog/pepfit-web:main` must be synchronized with the parent after each approved update. In Cloudflare Pages confirm the production repository and branch, build command `python3 scripts/build.py --production && python3 scripts/check.py`, and output directory `dist`. Confirm the successful deployment commit matches the synchronized fork head. If the production domain still serves a previous draft, retry the production deployment (and invalidate cached HTML if necessary), then verify all nine public routes and the not-found page. A GitHub merge or a successful preview alone is not proof of publication.

For privacy appeals, provide a written decision within the applicable statutory period; if denied, include the relevant regulator’s complaint mechanism where required (e.g. Washington's 45-day appeal response and Attorney General complaint link under RCW 19.373.040). Keep these operational instructions internal, not repeated on public legal pages.
