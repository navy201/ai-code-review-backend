# 🚀 AI-Powered Code Review Backend

This repository contains the backend for the **AI-Powered Code Review Platform**. It is built using Django REST Framework and provides secure REST APIs for authentication, AI-powered code reviews, dashboard statistics, reports, and user profile management.

---

# 🌐 Live Links

## Frontend Demo

https://ai-code-review-frontend-self.vercel.app/
## Backend API

https://ai-code-review-backend-cmhd.onrender.com

---

# 📌 Features

- JWT Authentication
- User Registration
- Login API
- AI Code Review API
- Dashboard Statistics API
- Review History API
- PDF Report Generation
- Profile Update API
- Change Password API
- Django Admin Panel

---

# 🛠 Tech Stack

- Python
- Django
- Django REST Framework
- SQLite
- JWT Authentication
- OpenRouter AI API
- ReportLab (PDF Generation)
- Render (Deployment)

---

# 📂 Project Structure

```
backend/
│── ai_code_review/
│── reviews/
│── users/
│── manage.py
│── requirements.txt
```

---

# 🔗 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /api/register/ | Register User |
| POST | /api/token/ | Login |
| POST | /api/token/refresh/ | Refresh JWT Token |
| POST | /api/review/ | AI Code Review |
| GET | /api/history/ | Review History |
| GET | /api/dashboard/ | Dashboard Statistics |
| GET | /api/reports/ | Reports |
| GET | /api/review-pdf/<id>/ | Download PDF Report |

---

# 🚀 Local Installation

Clone the repository

```bash
git clone https://github.com/navy201/ai-code-review-backend.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Apply migrations

```bash
python manage.py migrate
```

Create a superuser

```bash
python manage.py createsuperuser
```

Run the server

```bash
python manage.py runserver
```

---

# 🔐 Authentication

This project uses **JWT Authentication**.

Protected APIs require:

```
Authorization: Bearer <access_token>
```

---

# 🤖 AI Integration

The backend integrates with the **OpenRouter API** to:

- Detect Bugs
- Analyze Security Issues
- Suggest Performance Improvements
- Improve Readability
- Recommend Best Practices
- Generate Overall Code Score

---

# 📦 Deployment

- Frontend: Vercel
- Backend: Render

---

# 👨‍💻 Author

**Navya P**

GitHub Profile:
https://github.com/navy201

Frontend Repository:
https://github.com/navy201/ai-code-review-frontend

Backend Repository:
https://github.com/navy201/ai-code-review-backend

---

# ⭐ Support

If you found this project useful, please consider giving this repository a ⭐.
