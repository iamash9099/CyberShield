import os, re, sqlite3, secrets
from datetime import datetime, timezone
from pathlib import Path
from flask import Flask, render_template, request, jsonify

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = Path(os.environ.get('DATABASE_PATH', BASE_DIR / 'cybershield.db'))
# Use an absolute template directory so deployment working-directory changes
# cannot cause Jinja2 TemplateNotFound errors.
app = Flask(__name__, template_folder=str(BASE_DIR / 'templates'))
app.config['MAX_CONTENT_LENGTH'] = 32 * 1024  # 32 KB request limit


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with get_db() as db:
        db.execute('''CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            reference TEXT UNIQUE NOT NULL,
            category TEXT NOT NULL,
            platform TEXT,
            details TEXT NOT NULL,
            contact TEXT,
            created_at TEXT NOT NULL
        )''')


def classify(text):
    """Educational keyword demo only; not a validated AI/ML classifier."""
    groups = [
        ('threat', r'\b(kill you|hurt you|find you|beat you|threat)\b', 35),
        ('insult', r'\b(stupid|idiot|loser|useless|worthless|ugly|hate you|shut up)\b', 20),
        ('exclusion', r"\b(nobody wants you|go away|you don't belong)\b", 25),
        ('harassment', r'\b(keep messaging|leave me alone|stop contacting)\b', 12),
    ]
    points, hits = 0, []
    for name, pattern, weight in groups:
        matches = re.findall(pattern, text.lower())
        if matches:
            points += min(len(matches), 2) * weight
            hits.append(name)
    points = min(points, 100)
    if points >= 55:
        level = 'High concern'
        title = 'Potentially harmful language detected'
        advice = 'Consider saving evidence, blocking/reporting the account, and seeking support from a trusted person.'
    elif points >= 25:
        level = 'Medium concern'
        title = 'Some concerning language detected'
        advice = 'Consider the context and whether the behaviour is repeated or unwanted. Save evidence if you feel unsafe.'
    else:
        level = 'Low signal'
        title = 'No strong keyword signal detected'
        advice = 'If the message still feels harmful, trust your judgement and seek support. A low score does not prove a message is safe.'
    explanation = ('Possible signals: ' + ', '.join(hits) + '. Review the full context before drawing conclusions.'
                   if hits else 'No listed trigger phrases were found. Harmful behaviour can still be present without these keywords.')
    return {'score': points, 'level': level, 'title': title, 'explanation': explanation, 'advice': advice}


@app.get('/')
def home():
    return render_template('index.html')


@app.get('/health')
def health():
    return jsonify({'status': 'ok'})


@app.post('/api/analyze')
def analyze():
    data = request.get_json(silent=True) or {}
    text = data.get('text', '')
    if not isinstance(text, str) or not text.strip():
        return jsonify({'error': 'Please enter a message to analyze.'}), 400
    if len(text) > 5000:
        return jsonify({'error': 'Message is too long. Maximum 5,000 characters.'}), 400
    return jsonify(classify(text))


@app.post('/api/reports')
def create_report():
    data = request.get_json(silent=True) or {}
    category = str(data.get('category', '')).strip()[:100]
    platform = str(data.get('platform', '')).strip()[:100]
    details = str(data.get('details', '')).strip()
    contact = str(data.get('contact', '')).strip()[:254]
    if not category or not details:
        return jsonify({'error': 'Incident type and incident details are required.'}), 400
    if len(details) > 5000:
        return jsonify({'error': 'Incident details must be 5,000 characters or fewer.'}), 400
    if contact and not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', contact):
        return jsonify({'error': 'Please enter a valid email address or leave it blank.'}), 400
    reference = 'CS-' + secrets.token_hex(3).upper()
    created_at = datetime.now(timezone.utc).isoformat()
    with get_db() as db:
        db.execute('INSERT INTO reports (reference, category, platform, details, contact, created_at) VALUES (?, ?, ?, ?, ?, ?)',
                   (reference, category, platform, details, contact, created_at))
    return jsonify({'reference': reference, 'message': 'Report stored for demonstration purposes.'}), 201


init_db()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=False)
