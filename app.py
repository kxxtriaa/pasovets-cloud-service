import os
from datetime import datetime, timezone
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cloud PaaS Service - Пасовец В. В.</title>
    <style>
        body {
            margin: 0;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #0f172a;
            color: #f8fafc;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }
        .card {
            background-color: #1e293b;
            border: 1px solid #334155;
            border-radius: 16px;
            padding: 32px;
            max-width: 560px;
            width: 90%;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
        }
        .badge {
            display: inline-block;
            background-color: #065f46;
            color: #6ee7b7;
            padding: 6px 12px;
            border-radius: 999px;
            font-size: 13px;
            font-weight: 600;
        }
        h1 {
            margin: 16px 0 8px 0;
            font-size: 24px;
            color: #38bdf8;
        }
        p {
            margin: 6px 0;
            color: #cbd5e1;
            line-height: 1.5;
        }
        .meta {
            margin-top: 20px;
            background-color: #0f172a;
            border-radius: 10px;
            padding: 16px;
            font-family: Consolas, monospace;
            font-size: 13px;
            color: #a7f3d0;
        }
        .links {
            margin-top: 20px;
        }
        a {
            display: inline-block;
            background-color: #0284c7;
            color: #ffffff;
            text-decoration: none;
            padding: 10px 18px;
            border-radius: 8px;
            font-size: 14px;
            font-weight: 600;
        }
        a:hover {
            background-color: #0369a1;
        }
    </style>
</head>
<body>
    <div class="card">
        <span class="badge">● Web Service Online (Render PaaS)</span>
        <h1>Облачный сервис мониторинга узла</h1>
        <p><strong>Дисциплина:</strong> Технологии грид и облачных вычислений (ЛР № 1)</p>
        <p><strong>Выполнила:</strong> Пасовец Виктория Владимировна, гр. 362201</p>
        <p><strong>Факультет / кафедра:</strong> ФИБ, кафедра ИКТ БГУИР</p>
        <div class="meta">
            status: "running"<br>
            environment: "{{ env }}"<br>
            utc_time: "{{ now }}"<br>
            endpoint: "GET /"
        </div>
        <div class="links">
            <a href="/api/status">Открыть JSON-ответ (GET /api/status)</a>
        </div>
    </div>
</body>
</html>"""

@app.route("/", methods=["GET"])
def index():
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    env_name = os.environ.get("RENDER_SERVICE_NAME", "render-paas-production")
    return render_template_string(HTML_TEMPLATE, now=now_utc, env=env_name)

@app.route("/api/status", methods=["GET"])
def api_status():
    return jsonify({
        "service": "pasovets-cloud-service",
        "status": "online",
        "platform": "Render.com PaaS",
        "student": "Pasovets Viktoriya Vladimirovna",
        "group": "362201",
        "faculty": "FIB BSUIR",
        "timestamp_utc": datetime.now(timezone.utc).isoformat()
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
