# CyberShield — online-ready university project demo

A responsive Flask website with a keyword-based text screening demo and a SQLite-backed incident-report form.

## Run on your computer

1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (recommended):
   - Windows: `py -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install packages: `pip install -r requirements.txt`
5. Start: `python app.py`
6. Open `http://127.0.0.1:5000` in your browser.

## Publish online using Render + GitHub

1. Create a GitHub account and a new **public or private** repository named `cybershield`.
2. Upload all files and folders from this project to the repository root (`app.py`, `requirements.txt`, `Procfile`, `render.yaml`, `templates/`).
3. Sign in to Render and choose **New → Blueprint** (or create a Web Service).
4. Connect the GitHub repository. Render reads `render.yaml` and deploys the Flask app.
5. Wait for the deploy to finish, then open the `onrender.com` URL shown by Render.

For a manual Render Web Service, use:
- Runtime: Python
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

## Important limitations / before real use

- The detector is a simple keyword rules demo, **not an AI model** and not suitable for real moderation or safety decisions. It can produce false positives and false negatives.
- Reports contain sensitive details. This student demo has no login, admin authorization, encryption-at-rest policy, spam protection, or reviewer workflow. Do not collect real people's reports or sensitive personal data with it.
- SQLite data on many free cloud instances may be lost when the service restarts/redeploys. For persistent online storage, attach a persistent disk and set `DATABASE_PATH` to a path on it, or migrate to a managed PostgreSQL database.
- Before real deployment, add authentication, access controls, CSRF/rate limiting, secure retention/deletion, privacy notice and consent, backups, and human review/appeal processes.
