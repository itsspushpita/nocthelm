# Nocthelm

A two-page **Flask** website built with Jinja templates, HTML, CSS, and vanilla JavaScript.

**Live Demo:** [nocthelm.onrender.com](https://nocthelm.onrender.com)

## Pages

- `/` — Landing page
- `/platform` — Platform overview page

Includes client-side/server-side form validation on the briefing form with a confirmation state on submission (no data is stored or sent externally).

## Tech Stack

- **Backend:** Python, Flask, Jinja2
- **Frontend:** HTML, CSS, JavaScript
- **Production Server:** Gunicorn (configured for Linux via `requirements.txt`)
- **Deployment:** Render Blueprint (`render.yaml`)

## Run Locally

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

### macOS / Linux

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open `http://127.0.0.1:5000/` and `http://127.0.0.1:5000/platform`.

## Deploy on Render

Connect this repository to Render using **New + → Blueprint**. Render reads `render.yaml`, installs `requirements.txt`, and serves the app with Gunicorn.

## License

This project is licensed under the [MIT License](LICENSE).
