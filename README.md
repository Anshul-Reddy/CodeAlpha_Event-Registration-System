# 🎉 Event Registration System

A simple and responsive **Event Registration System** built using **Django**. Users can browse events, view event details, register for an event, view their registrations, and cancel registrations. The project demonstrates Django's MVC (MVT) architecture, database relationships, forms, and CRUD operations.

---

## 📸 Preview

### 🏠 Home Page
Displays all available events with options to view details or register.

### 📄 Event Details
Shows complete information about a selected event.

### 📝 Registration Form
Users can register by entering their name and email.

### 📋 My Registrations
View all registered events along with registration details.

### ❌ Cancel Registration
Users can cancel their registration with a single click.

---

## ✨ Features

- 📅 View available events
- 📖 View complete event details
- 📝 Register for an event
- 👤 Store user registrations in the database
- 📋 View all registrations
- ❌ Cancel registrations
- 🔧 Django Admin Panel for managing events and registrations
- 🎨 Clean and responsive UI

---

## 🛠️ Tech Stack

- **Backend:** Django (Python)
- **Frontend:** HTML, CSS
- **Database:** SQLite
- **ORM:** Django ORM

---

## 🗄️ Database Models

### Event

- Title
- Description
- Date
- Location

### Registration

- Name
- Email
- Event (ForeignKey)


##  Admin Panel

Create a superuser

```bash
python manage.py createsuperuser
```

Login here

```
http://127.0.0.1:8000/admin/
```

Use the admin panel to

- Add Events
- Manage Registrations
- Delete Registrations

---

##  Concepts Practiced

- Django Project Structure
- Models
- Django ORM
- Model Relationships (ForeignKey)
- Views
- URL Routing
- Templates
- Forms & ModelForms
- GET & POST Requests
- CRUD Operations
- Django Admin
- Database Migrations

---

## 🎯 Future Improvements

- User Authentication
- Login & Signup
- Search Events
- Event Categories
- Event Images
- Email Confirmation
- Dashboard for Organizers
- REST API using Django REST Framework
- PostgreSQL Deployment

---

## 👨‍💻 Author

**Anshul Reddy**

- GitHub: https://github.com/Anshul-Reddy
- LinkedIn: https://www.linkedin.com/in/k-anshul-reddy/

---

⭐ If you found this project useful, consider giving it a star!
