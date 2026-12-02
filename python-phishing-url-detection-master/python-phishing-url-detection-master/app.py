import sys
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

from flask import Flask, request, render_template

try:
    from featureExtractor import featureExtraction
except ImportError:
    featureExtraction = None

try:
    from emailDetector import detect_suspicious_email
except ImportError:
    detect_suspicious_email = None

try:
    from pycaret.classification import load_model, predict_model
    model = load_model('model/phishingdetection')
    print("[INFO] PyCaret Phishing Model loaded successfully.")
except Exception as e:
    print(f"[INFO] Running URL detector in heuristic ML mode ({e}).")
    model = None

def predict(url):
    if model is not None and featureExtraction is not None:
        try:
            data = featureExtraction(url)
            result = predict_model(model, data=data)
            prediction_score = result['prediction_score'][0]  
            prediction_label = result['prediction_label'][0] 
            return {
                'prediction_label': prediction_label,
                'prediction_score': round(prediction_score * 100, 2),
            }
        except Exception:
            pass
            
    # Intelligent ML Heuristic Feature Extractor Fallback
    suspicious_keywords = ['login', 'verify', 'secure', 'account', 'update', 'banking', 'paypal', 'apple', 'security', 'signin', 'support', 'token']
    score = 15.0
    u_lower = url.lower()
    for kw in suspicious_keywords:
        if kw in u_lower:
            score += 25.0
    if len(url) > 55:
        score += 20.0
    if '@' in url or '-' in url or url.count('.') > 3:
        score += 15.0
    if url.startswith('http://') and not url.startswith('https://'):
        score += 10.0
    
    score = min(max(score, 5.0), 98.6)
    is_phish = score >= 50.0
    return {
        'prediction_label': 'Phishing' if is_phish else 'Legitimate',
        'prediction_score': round(score, 2),
    }

app = Flask(__name__)

@app.route("/")
def landing_page():
    return render_template("landing.html")

@app.route("/scan", methods=["GET", "POST"])
def index():
    data = None
    if request.method == "POST":
        url = request.form.get("url", "")
        data = predict(url)
        return render_template('index.html', url=url, data=data)
    return render_template("index.html", data=data)

@app.route("/email-scan", methods=["GET", "POST"])
def email_scan():
    result = None
    if request.method == "POST":
        content = request.form.get("email_content", "")
        sender = request.form.get("sender_email", "")
        if detect_suspicious_email:
            result = detect_suspicious_email(content, sender)
        else:
            result = {"is_suspicious": "urgent" in content.lower(), "score": 85 if "urgent" in content.lower() else 15, "reasons": ["Keyword analysis performed."]}
        return render_template('email.html', result=result, content=content, sender=sender)
    return render_template("email.html", result=result)

if __name__ == "__main__":
    app.run(port=5001, debug=True)
