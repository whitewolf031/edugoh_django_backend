# 🎓 Edugoh Backend — ALC (Olmaliq Learning Centers)

> Olmaliqdagi o‘quv markazlari platformasi uchun ishlab chiqilgan zamonaviy Django REST API backend tizimi.

---

## 🛠️ Backend Stack

| Texnologiya | Paket | Versiya | Vazifasi | Alternativalar |
|---|---|---|---|---|
| Framework | Django | 5.1.4 | Kuchli va xavfsiz backend framework | Flask, FastAPI |
| API | Django REST Framework | 3.15.2 | REST API yaratish | FastAPI, Django Ninja |
| Language | Python | 3.11.9 | Backend dasturlash tili | Node.js, Go |
| Database | PostgreSQL | 18 | Relational ma’lumotlar bazasi | MySQL, MongoDB |
| Database Driver | psycopg2-binary | 2.9.10 | PostgreSQL bilan ulanish | psycopg |
| Authentication | djangorestframework-simplejwt | 5.3.1 | JWT access/refresh token auth | Auth0 |
| API Docs | drf-spectacular | 0.27.2 | Swagger/OpenAPI dokumentatsiya | drf-yasg |
| Environment Config | python-decouple | latest | `.env` konfiguratsiya | environs |
| CORS | django-cors-headers | latest | Frontend bilan ulanish | custom middleware |
| File Handling | Pillow | latest | Rasm upload va processing | OpenCV |
| Filtering | django-filter | latest | API filterlash | custom filtering |

---

## 📌 Loyiha haqida

**Edugoh Backend** — bu ALC (Olmaliq Learning Centers) platformasining backend qismi bo‘lib, foydalanuvchilar, o‘quv markazlari, sharhlar, arizalar va statistika ma’lumotlarini boshqarish uchun ishlab chiqilgan REST API tizimi.

Backend quyidagilar asosida qurilgan:

- JWT Authentication
- Modular Django Apps
- PostgreSQL Database
- Swagger/OpenAPI Documentation
- Role-based Permissions
- Scalable REST Architecture

---

## ✨ Asosiy imkoniyatlar

| Funksiya | Tavsif |
|---|---|
| 🔐 JWT Auth | Access va Refresh token orqali autentifikatsiya |
| 👤 User Management | Foydalanuvchilarni boshqarish |
| 🏫 Centers API | O‘quv markazlarini CRUD boshqarish |
| 📋 Applications | O‘quv markazlariga ariza yuborish |
| ⭐ Reviews | Sharh va reyting tizimi |
| 📊 Statistics | Platforma statistikasi |
| 🛡️ Permissions | Role-based access control |
| 📄 Swagger Docs | OpenAPI dokumentatsiya |
| ⚡ Modular Structure | App-based architecture |

---

## 📁 Backend Arxitekturasi

```bash
edugoh/
├── api/
│   ├── migrations/
│   ├── swagger/
│   ├── __init__.py
│   └── urls.py
│
├── apps/
│   ├── auth/          # JWT authentication
│   ├── categories/    # Kategoriya moduli
│   ├── centerReq/     # Markaz arizalari
│   ├── centers/       # O‘quv markazlari
│   ├── leads/         # Lead management
│   ├── reviews/       # Sharh va reytinglar
│   ├── stats/         # Statistika
│   └── users/         # User management
│
├── common/
│   ├── migrations/
│   ├── __init__.py
│   ├── exceptions.py  # Custom exceptionlar
│   ├── models.py      # Abstract/base modellar
│   ├── pagination.py  # Global pagination
│   └── permissions.py # Custom permissions
│
├── config/
│   ├── settings/
│   │   ├── base.py
│   │   ├── local.py
│   │   └── production.py
│   ├── __init__.py
│   ├── asgi.py
│   ├── urls.py
│   └── wsgi.py
│
├── .env.example
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt
```

---

## 🧱 Arxitektura yondashuvi

### 📦 Modular App Structure

Har bir asosiy funksional qism alohida Django app sifatida yozilgan:

- `users` → foydalanuvchilar
- `centers` → o‘quv markazlari
- `reviews` → sharhlar
- `stats` → statistika
- `auth` → autentifikatsiya

Bu yondashuv:

- kodni maintain qilishni osonlashtiradi
- scaling uchun qulay
- team collaborationni yaxshilaydi

---

## 🔐 Authentication

Loyihada JWT authentication ishlatiladi.

### Paket

```bash
djangorestframework-simplejwt
```

### Tokenlar

- Access Token
- Refresh Token

### Endpointlar

| Method | Endpoint | Tavsif |
|---|---|---|
| POST | `/api/auth/login/` | Login |
| POST | `/api/auth/register/` | Register |
| POST | `/api/auth/refresh/` | Token yangilash |
| POST | `/api/auth/logout/` | Logout |

---

## 📄 API Documentation

Swagger/OpenAPI dokumentatsiya avtomatik generatsiya qilinadi.

### Swagger

```bash
/api/docs/
```

### Redoc

```bash
/api/redoc/
```

---

## 🚀 Loyihani ishga tushirish

### Talablar

- Python 3.11+
- PostgreSQL 18
- pip
- virtualenv

---

## 📥 O‘rnatish

```bash
# Reponi klonlash
git clone <repository-url>

cd edugoh
```

### Virtual environment yaratish

```bash
python -m venv venv
```

### Aktivlashtirish

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Paketlarni o‘rnatish

```bash
# pip install -r requirements.txt
pip install -r requirements/base.txt
```

---

## ⚙️ Environment Variables

`.env` fayl yarating:

```env
DEBUG=True

SECRET_KEY=your-secret-key

DB_NAME=edugoh
DB_USER=postgres
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=5432

ALLOWED_HOSTS=127.0.0.1,localhost
```

---

## 🗄️ Database Migration

```bash
python manage.py makemigrations

python manage.py migrate
```

---

## 👤 Superuser yaratish

```bash
python manage.py createsuperuser
```

---

## ▶️ Serverni ishga tushirish

```bash
python manage.py runserver
docker-compose up -d --build
```

Server:

```bash
http://127.0.0.1:8000
```

---

## 📚 API Modullari

| Modul | Tavsif |
|---|---|
| `auth` | JWT authentication |
| `users` | User profile va role management |
| `centers` | O‘quv markazlari |
| `categories` | Kategoriyalar |
| `centerReq` | Markaz qo‘shish arizalari |
| `reviews` | Sharhlar va reyting |
| `stats` | Platform statistikasi |
| `leads` | Marketing leadlari |

---

## 🛡️ Security

- JWT Authentication
- Custom permissions
- Environment variables
- Protected admin endpoints
- CORS configuration
- Input validation

---

## 📈 Kelajakdagi rejalar

- Email verification
- Notification system
- Redis caching
- Celery background jobs
- Elasticsearch search
- Docker deployment
- CI/CD pipeline

---

## 👥 Jamoa

**iTechUz** jamoasi tomonidan ishlab chiqilgan.

- 📧 Email: info@itechuz.uz
- 🌐 GitHub: github.com/iTechUz

---

## 📄 Litsenziya

Bu loyiha **MIT** litsenziyasi ostida tarqatiladi.

---

> _"Ta’lim markazlarini topish endi yanada oson."_ 🚀