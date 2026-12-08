# Cloud PaaS Web Service (ЛР № 1 - ТГиОВ)

Динамическое серверное веб-приложение на базе **Python + Flask + Gunicorn** для развертывания в облачной платформе **Render.com (PaaS)**.

- **Студентка:** Пасовец В. В., гр. 362201 (ФИБ, БГУИР)
- **Конечные точки:**
  - `GET /` - HTML-страница статуса облачного сервиса
  - `GET /api/status` - JSON-объект с телеметрией сервиса
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT`
