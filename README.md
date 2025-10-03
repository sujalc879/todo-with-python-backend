# 📝 Flask Notes App with React Frontend

## A simple Notes CRUD application built with Flask (Python) for the backend and React.js (Vite + Tailwind + Framer Motion) for the frontend.

Features:

• 📌 Add, Edit, Delete notes

• 📋 View all notes

• 🎨 Smooth UI with animations (Framer Motion + Tailwind CSS)

• 🗄️ SQLite database support

## 🚀 Setup Instructions

# 1️⃣ Backend (Flask)

Prerequisites :

• Python 3.9+

• pip (Python package manager)


## Install dependencies

```bash

cd Flask-notes
pip install flask flask-cors
```

## Run the backend

```bash

python app.py
```

By default, it runs at:
👉 http://127.0.0.1:5001

Test it in browser:
http://127.0.0.1:5001
 → should return a welcome message.


 # 2️⃣ Frontend (React + Vite)

Prerequisites

• Node.js 18+

• npm (or yarn/pnpm)


## Install dependencies

```bash

cd frontend
npm install
```

## Run the frontend

```bash

npm run dev
```

By default, it runs at:
👉 http://127.0.0.1:5173


# 🎨 Frontend Features

• View notes → Fetches from /notes

• Add new note → Posts to /notes

• Edit note → Updates via /notes/:id

• Delete note → Deletes via /notes/:id