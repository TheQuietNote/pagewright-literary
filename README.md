# Pagewright Literary website

## Deploy on GitHub Pages
1. Form: get a free access key at web3forms.com using pagewrightliterary@gmail.com. Paste it into WEB3_KEY in build.py. In its dashboard, set submission retention to 24 months or less to match the privacy policy.
2. Create a public GitHub repository (private needs a paid plan). Publish this whole folder to its `main` branch with GitHub Desktop, so the hidden `.github` folder is included.
3. Repository Settings > Pages > Source: GitHub Actions. Then run "Deploy site" under Actions.
4. Settings > Pages > Custom domain: enter pagewrightlit.com.ng and save. Do this before changing DNS.
5. At your DNS provider, replace only old web records with:
   - A records, host @: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - CNAME, host www: YOUR-USERNAME.github.io
   Leave all MX and TXT records (Zoho Mail) untouched.
6. When the DNS check passes (up to 24 hours), tick Enforce HTTPS.
7. Send a test message through the contact form.

## Updating
Ventures and pages are edited in build.py (venture list V; page(...) calls). Analytics: set GA in build.py; a consent banner then appears.

## Design system
Colors, type and components (.btn, .rows, .split, .shot, section tones) are in assets/s.css.

## Maintenance
Monthly: test the form and links. Yearly: renew the domain. Keep this folder backed up (a Git repository is best).
