# PepFit website

Static website for https://pepfit.app, operated by Kabir Kalani. Python 3 is the only build dependency.

## Build and deploy

```sh
python3 scripts/build.py --production
python3 scripts/check.py
```

Cloudflare Pages: build command above, output directory `dist`. The default build also produces the approved public site. Use `python3 scripts/build.py --preview` for a noindex preview.

Update `site-config.json` for verified service details and store links. The public address field remains empty in the source so the deployment configuration can supply it; an empty field renders no placeholder. Do not enter private credentials or an invented address. Confirm applicable address and other legal disclosure requirements for each distribution territory. 

The operator authorized publishing the submission website on December 21, 2026. The published policies reflect the app privacy handoff and owner-confirmed Free Supabase plan, no PITR, and no affiliates. Standard API/database log retention is documented in [Supabase pricing](https://supabase.com/pricing); [Free plan backup information](https://supabase.com/kb/faqs/platform/free-plan-backups). Support retention is expressed by purpose rather than an unverified fixed term.

Signed mobile build data-flow verification remains a separate release task; the config flag is not a representation of signed-build validation. Confirm actual provider contracts, deployed configuration, deletion behavior and mailbox operation. Check live HTTPS pages after deployment. Update policies before introducing analytics, crash reporting or new data flows.

## Public routes

/ · /support/ · /privacy/ · /terms/ · /delete-account/ · /consumer-health-privacy/ · /methodology/ · /medical-disclaimer/ · /ai-usage/

The site uses the supplied PepFit vial artwork, not generated mock app screens.
