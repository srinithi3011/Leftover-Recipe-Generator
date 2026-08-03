# Leftover Recipe Web App

A simple Flask app that lets users search recipes by ingredients and shows YouTube video links.

## Run Locally

```bash
pip install -r requirements.txt
python app.py
```

Then open `http://127.0.0.1:5000`.

## Deploy

This app is ready for deployment to platforms like Render, Railway, or Heroku.

### Example: Render
1. Push this repository to GitHub.
2. Create a new Web Service on Render.
3. Connect your GitHub repo.
4. Use `pip install -r requirements.txt` as the build command.
5. Use `gunicorn --bind 0.0.0.0:$PORT app:app` as the start command.

### Example: Heroku
```bash
heroku create
git push heroku main
```

The app uses `Procfile` to start Gunicorn in production.
