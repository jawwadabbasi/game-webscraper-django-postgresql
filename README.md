# 🎮 Game Price Tracker (Django + PostgreSQL)

A real-time video game price tracker built with **Django**, **PostgreSQL**, and **Selenium**.  
This project scrapes the top-selling games from **Steam**, stores them in a database, and displays prices, ratings, and discounts through a clean Django-powered web dashboard.

---

## 🚀 Features

- 🕹️ Scrapes top-selling games from **Steam**
- 💾 Stores game data (title, vendor, price, rating, release date, etc.) in **PostgreSQL**
- 🧠 Prevents duplicate entries using `update_or_create`
- 📊 Displays data on a Django-powered web dashboard
- 🔄 Supports sorting, filtering, and pagination
- 🧰 Includes Django admin for easy data management

---

## 🏗️ Tech Stack

**Backend**
- Django (Python 3.13)
- PostgreSQL
- Selenium (Web scraping)
- Django ORM (for database operations)

**Frontend**
- Django Templates + Tailwind CSS (basic styling)

**Infrastructure**
- Runs locally via Django’s built-in server
- Database migrations handled by Django ORM

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/game-price-tracker-django-postgresql.git
cd game-price-tracker-django-postgresql
```

### 2️⃣ Create and Activate Virtual Environment
```bash
python3 -m venv .venv
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Database
Edit `gamescout/settings.py` to match your PostgreSQL credentials.

### 5️⃣ Run Migrations
```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

### 6️⃣ Run the Steam Scraper
```bash
python3 manage.py scraper_steam
```

### 7️⃣ Start the Server
```bash
python3 manage.py runserver
```

Visit: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)  
You’ll see your live dashboard with all scraped games.

---

## 🧩 Project Structure

```
gamescout/
├── catalog/
│   ├── models.py             # Game model
│   ├── views.py              # Dashboard rendering
│   ├── api_views.py          # Optional API endpoints
│   ├── templates/
│   │   └── catalog/game_list.html
│   ├── management/
│   │   └── commands/scraper_steam.py  # Custom scrape command
│   └── scripts/scraper_steam.py       # Selenium scraper logic
│
├── gamescout/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── manage.py
```

---

## 📦 Example Output

```
🚀 Starting Steam scraper...
🎮 Found 550 games after scrolling.
✅ Steam scraping completed successfully!
```

---

## 🏁 License

This project is licensed under the **MIT License** — free for personal and commercial use.