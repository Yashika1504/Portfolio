# Yashika Sharma — Portfolio (Flask + 3D background)

A full-stack developer portfolio built with **Python (Flask)** on the
backend and a **Three.js 3D animated network background** on the frontend.

## What's inside

```
portfolio/
├── app.py                 # Flask app — all your content lives in one dict here
├── requirements.txt
├── templates/
│   └── index.html         # Jinja2 template, pulls data from app.py
└── static/
    ├── css/style.css      # design system (dark theme, violet/emerald accents)
    ├── js/background.js   # Three.js 3D node-network background
    ├── js/main.js         # terminal typing effect + scroll reveals
    └── img/profile.jpg
```

## Run it locally

```bash
cd portfolio
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open **http://localhost:5000** in your browser.

## Editing your content

You don't need to touch the HTML. Everything — name, bio, projects,
experience, skills, education — lives in the `PROFILE` dictionary at the
top of `app.py`. Edit that dict and refresh the page.

## Deploying

This is a standard Flask app, so it deploys anywhere Flask does:
- **Render / Railway / Fly.io** — connect the repo, they auto-detect Flask
- **PythonAnywhere** — free tier works well for a portfolio
- **Vercel/Netlify** — would need a small serverless wrapper since they're
  built for static/Node sites, not native Flask

For production, run behind gunicorn instead of the dev server:
```bash
pip install gunicorn
gunicorn app:app
```

## Notes

- The photo used is the one from your resume; swap
  `static/img/profile.jpg` with a different headshot any time.
- Personal ID documents (PAN/Aadhaar) from your uploaded PDF were **not**
  used anywhere in this site — only professional/resume content.
- The background network reacts subtly to mouse movement and respects
  `prefers-reduced-motion` for accessibility.
