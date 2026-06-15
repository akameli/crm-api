# Django CRM API 🚀

A robust Customer Relationship Management (CRM) API built with Django and Django REST Framework. This project provides a full backend solution for managing leads, customers, and business interactions.

## 🛠 Tech Stack
* **Backend:** Python, Django
* **API Framework:** Django REST Framework (DRF)
* **API Documentation:** Swagger UI (drf-yasg), ReDoc
* **Database:** SQLite (Development) / PostgreSQL or MySQL (Production Ready)

## ✨ Features
* Complete CRUD operations for Leads, Customers, and Interactions.
* Interactive API documentation using Swagger UI.
* Built-in Django Admin interface for easy data management.
* Clean, scalable, and RESTful architecture.

## 🚀 How to Run Locally

Follow these steps to get the project running on your local machine:

**1. Clone the repository:**
git clone https://github.com/akameli/django-crm.git
cd django-crm

**2. Create a virtual environment:**
python -m venv venv

**3. Activate the virtual environment:**
* On Windows:
.\venv\Scripts\activate
* On macOS/Linux:
source venv/bin/activate

**4. Install dependencies:**
pip install -r requirements.txt

**5. Apply database migrations:**
python manage.py makemigrations
python manage.py migrate

**6. Create a superuser (for Django Admin):**
python manage.py createsuperuser

**7. Run the development server:**
python manage.py runserver


## 🌐 API Documentation
Once the server is running, you can access the interactive API documentation at:
* **Swagger UI:** `http://127.0.0.1:8000/swagger/`
* **ReDoc:** `http://127.0.0.1:8000/redoc/`
* **Django Admin:** `http://127.0.0.1:8000/admin/`

## 📞 Contact
Developed by **Ali Kameli**
* 🌐 Website: seyrosam.ir
* ✈️ Telegram: @akameli_68
* 🐙 GitHub: @akameli