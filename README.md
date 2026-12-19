# PepFit website
Static, dependency-free website for pepfit.app. This repository is independent of the PepFit mobile application. The design uses the supplied vial artwork and a minimal typography-led composition.

## Preview
Python 3 is the only build dependency.
```sh
python3 scripts/build.py
python3 -m http.server 8000 --directory dist
```
Open http://localhost:8000. The draft is noindex and contact information is not invented.

## Production
Fill verified information in site-config.json, obtain approval of all legal drafts in src/legal, reconcile actual release features and set legalApproved to true. Confirm monitored support and privacy/deletion email addresses by real tests. Set store links only when the listings are available. Review data-processing details, jurisdiction, retention and affiliates with the owner/advisor.
```sh
python3 scripts/build.py --production
python3 scripts/check.py
```
Use a static hosting provider with build command `python3 scripts/build.py --production` and output directory `dist`. Set Python 3 in host configuration. The build fails while required values are blank. Ensure directory index routing (e.g. /privacy/) and custom 404 handling, HTTPS and correct host DNS records. Configure the mobile app's privacy and terms URLs only after the approved pages are public. No domain changes are made by the project.

## Routes
/ • /support/ • /privacy/ • /terms/ • /delete-account/ • /consumer-health-privacy/ • /methodology/ • /medical-disclaimer/ • /404/

## Assets
- icon.png, icon-small.png and favicon.png: the supplied transparent vial artwork framed on pure black.
- No generated photography or mock app screens are present.
- Genuine signed-build screenshots may be supplied later, but are not required for the current minimal design.
- Legal content preserves the December 17 draft documents. Verify all legal details before publication.

## December 18 release coordination

- Brand: FrameMint (India Udyam-registered sole proprietorship); the actual legal proprietor is still required for the privacy policy and terms. Do not put identity documents, credentials or reviewer passwords in this repo.
- Confirmed monitored support/privacy inbox: support@pepfit.app.
- Keep the EAS production paths exactly /privacy and /terms. Also publish /support and /delete-account without authentication.
- The private preview intentionally displays an explicit review-draft notice and unresolved fields. The production build blocks if data flows, operator, contact, retention, region, effective date, affiliate disclosures, or legal approval remain unconfirmed. A business-address omission can be configured only after applicable legal review; don't substitute a home address or invent one.
- Reconcile guest access, foreground auto imports, AI/photo consent, sync availability and production retention against the actual released mobile build.
- Await the coding agent's WEBSITE-PRIVACY-HANDOFF.md. Reconcile enabled AI modes, actual provider contract, photo transmission consent, source/derived imported health-data exclusions, in-app deletion path, cloud sync state, logging, retention, permissions and backup exclusions against the signed release; revise the legal documents as necessary. Do not set releaseDataFlowsVerified to true simply to unblock deployment.
- Domain deployment remains separate: use the production build on the verified pepfit.app host; do not submit preview links to stores.

### Website icon update
The website now uses the exact user-supplied transparent PepFit-Final-Vial-Cutout(1).webp as its hero artwork on solid black. Small navigation, favicon and social-card PNGs frame the same artwork on black without redrawing or distorting it. Mobile native icon assets are unchanged by this website revision.

## GitHub deployment
This is the standalone website source. The private preview hosting manifest is intentionally omitted. Cloudflare Pages or another static host can build with the commands above. Do not commit credentials or non-public personal details.

## December 19 methodology and release review
- Methodology mirrors the app's December 19 elimination screen and lab parser tests; 65 label-source entries come from the mobile catalog, whose clinical review remains pending. No numeric half-life is certified by this website.
- The privacy/terms revisions follow WEBSITE-PRIVACY-HANDOFF.md and native purchase code. Verify final signed-build flags, Apple account-token revocation, purchase availability and provider retention before setting releaseDataFlowsVerified or legalApproved. The existing gate remains active; do not invent owner data.
