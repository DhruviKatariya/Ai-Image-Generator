# Ai-Image-Generator
Ai Image Generator
# 🎨 AI Image Generator using Django, Gemini AI & Cloudflare AI

An AI-powered Image Generator built with **Django**, **Google Gemini AI**, and **Cloudflare AI (Stable Diffusion XL Lightning)**.

The application enhances a user's text prompt using Gemini AI and then generates high-quality AI images using Cloudflare's Stable Diffusion XL Lightning model.

---

## 🚀 Features

- ✨ AI Prompt Enhancement using Gemini 2.5 Flash
- 🖼️ Generate Multiple AI Images
- ⚡ Cloudflare AI (Stable Diffusion XL Lightning)
- 💾 Automatically Save Generated Images
- 📂 Store Images in Media Folder
- 📥 Download Generated Images
- 🎨 Responsive Bootstrap UI
- 🔐 Environment Variables using `.env`
- 🐍 Built with Django 6

---

## 🛠️ Technologies Used

- Python 3.x
- Django 6
- Google Gemini API
- Cloudflare Workers AI
- Stable Diffusion XL Lightning
- Bootstrap 5
- HTML
- CSS
- JavaScript
- SQLite

---

## 📁 Project Structure

```
AI_Image_Generator/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── image_app/
│   ├── views.py
│   ├── urls.py
│   ├── models.py
│   ├── admin.py
│   ├── apps.py
│   ├── templates/
│   │   └── image_app/
│   │       └── home.html
│   └── static/
│       ├── css/
│       └── js/
│
├── media/
│   └── generated/
│
├── manage.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI_Image_Generator.git

cd AI_Image_Generator
```

---

### 2. Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
CLOUDFLARE_ACCOUNT_ID=YOUR_ACCOUNT_ID

CLOUDFLARE_API_TOKEN=YOUR_API_TOKEN

GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

---

### 5. Apply Migrations

```bash
python manage.py makemigrations

python manage.py migrate
```

---

### 6. Run the Server

```bash
python manage.py runserver
```

Open your browser

```
http://127.0.0.1:8000/
```

---

## 🎯 How It Works

1. User enters a prompt.
2. Gemini AI improves the prompt into a detailed image prompt.
3. The improved prompt is sent to Cloudflare AI.
4. Stable Diffusion XL Lightning generates AI images.
5. Images are saved in the `media/generated` folder.
6. Generated images are displayed on the web page.

---

## 📸 Screenshots

### Home Page

(Add screenshot here)

### Generated Images

(Add screenshot here)

---

## 📦 API Used

### Google Gemini

- Prompt Enhancement
- Model: Gemini 2.5 Flash

### Cloudflare Workers AI

- Stable Diffusion XL Lightning
- AI Image Generation

---

## 📚 Future Improvements

- User Authentication
- Prompt History
- Image Gallery
- Favorite Images
- Download All Images
- Image Styles
- Negative Prompts
- Image Size Selection
- Image Generation History
- Dark Mode
- Deployment on Render/AWS

---

## 👩‍💻 Author

**Dhruvi Katariya**

Python & Django Developer

GitHub: https://github.com/YOUR_USERNAME

LinkedIn: https://www.linkedin.com/in/YOUR_PROFILE

---

## ⭐ Support

If you found this project useful, please give it a ⭐ on GitHub.

---

## 📄 License

This project is developed for educational and learning purposes.



## 📸 Screenshots

### 🏠 Home Page

![Home Page](screenshots/home.png)

The home page allows users to enter a text prompt and generate AI-powered images.

---