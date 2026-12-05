# CyberShield — corrected online deployment package

## Fix for `jinja2.exceptions.TemplateNotFound: index.html`
This package has a flat repository layout. `app.py` and the `templates/` folder are at the same project root. `app.py` also configures Flask with an absolute template directory.

## Required GitHub repository structure

```text
CyberShield/
├── app.py
├── requirements.txt
├── Procfile
├── render.yaml
└── templates/
    └── index.html
```

Do not commit an extra outer `CyberShield_Online/` folder around these files.

## Deploy on Render
1. Upload/commit the *contents* of this folder to the root of your GitHub repository.
2. In Render, open your Web Service → Settings → Build & Deploy.
3. Set **Root Directory** to blank (or `.`). If you instead keep the project nested in a folder named `CyberShield_Online`, set Root Directory to `CyberShield_Online`.
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `gunicorn app:app`
6. Save and choose **Manual Deploy → Clear build cache & deploy**.
7. Check `/health` (should return `{"status":"ok"}`), then `/`.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Prototype limitations
The detector is a simple keyword-based demonstration, not a trained or validated AI model. Incident reports are stored in SQLite. Configure persistent storage / a managed database and add authentication, authorization, encryption, retention controls, and human review before collecting real reports. Do not use automated scores as proof or as the sole basis for moderation or disciplinary action.
