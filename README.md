# TEMPTATION - Modern Restaurant Management & Online Food Ordering System

![TEMPTATION Restaurant](https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=1200&auto=format&fit=crop&q=80)

**TEMPTATION** is a full-stack, responsive, luxury-themed Restaurant Management and Online Food Ordering web application built with **Python Django**, **Bootstrap 5**, **JavaScript**, and **SQLite/MySQL**.

---

## 🌟 Key Features

1. **Elegant Luxury UI**: Dark obsidian and warm gold theme with responsive Bootstrap 5 cards, hover animations, and smooth mobile experience.
2. **Food Menu by Category**: Filter dishes across **Breakfast**, **Lunch**, and **Dinner**, with dietary tags (**Pure Veg** / **Non-Veg**) and live search.
3. **Cart Management**: Add items, increment/decrement quantities, remove dishes, and dynamic subtotal + GST + free delivery threshold calculation.
4. **Checkout & Multi-Payment Flow**: Place orders with customer details and choose from **Cash on Delivery (COD)**, **UPI**, **Credit/Debit Card**, or **Net Banking**.
5. **Real-time Order Tracking**: Unique Order IDs (e.g. `TMP-A38C7D21`) and customer order history with status badges (`Pending`, `Preparing`, `Out for Delivery`, `Delivered`, `Cancelled`).
6. **Online Table Reservation**: Date and time booking form with guest count validation and booking history.
7. **Interactive Photo Gallery**: Category-filtered image grid with click-to-preview lightbox modal.
8. **Contact & Location**: Contact inquiry form saved to database with embedded interactive Google Maps.
9. **Custom Django Admin Panel**: Manage dishes, orders, reservations, contact messages, and gallery items.

---

## 🛠️ Tech Stack

- **Backend**: Python 3, Django 5+ / 6+
- **Frontend**: HTML5, CSS3, Bootstrap 5.3, Bootstrap Icons, JavaScript
- **Database**: SQLite (Production compatible with PostgreSQL / MySQL)
- **Static File Serving**: WhiteNoise
- **WSGI HTTP Server**: Gunicorn

---

## 🚀 Local Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/temptation-restaurant.git
cd temptation-restaurant
```

### 2. Create and activate a virtual environment
```bash
# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1

# Linux / macOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run database migrations
```bash
python manage.py migrate
```

### 5. Seed sample restaurant data (dishes, gallery, admin)
```bash
python manage.py seed_data
```

> **Default Admin Credentials**:
> - **Username**: `admin`
> - **Password**: `admin123`
> - **Admin URL**: `http://127.0.0.1:8000/admin/`

### 6. Start development server
```bash
python manage.py runserver
```
Visit: `http://127.0.0.1:8000/`

---

## 🌐 Live Deployment Guide (Render.com - 100% Free)

Deploy your live website in 5 minutes:

1. Push your code to your GitHub repository.
2. Sign up / Log into [Render.com](https://render.com/).
3. Click **New +** &rarr; **Web Service**.
4. Connect your `temptation-restaurant` GitHub repository.
5. Configure the service:
   - **Name**: `temptation-restaurant`
   - **Environment**: `Python 3`
   - **Region**: Closest to you (e.g., Singapore / Frankfurt / Oregon)
   - **Branch**: `main`
   - **Build Command**: `./build.sh` (or `pip install -r requirements.txt && python manage.py collectstatic --no-input && python manage.py migrate && python manage.py seed_data`)
   - **Start Command**: `gunicorn temptation.wsgi:application`
6. Under **Advanced**, add Environment Variable:
   - `PYTHON_VERSION`: `3.11.9` (or `3.12.0`)
7. Click **Create Web Service**.
8. Once deployed, Render gives you a live link like `https://temptation-restaurant.onrender.com`!

---

## 🧪 Running Tests

```bash
python manage.py test
```
All 7 test suites pass with 0 errors.

---

## 📄 License

This project is created for educational, portfolio, and MCA academic demonstration purposes.
