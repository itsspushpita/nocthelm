<!-- Nocthelm website installation and run instructions. -->
# Nocthelm Website

A two-page Flask site built with Jinja templates, plain HTML, CSS, and a small amount of JavaScript.

## Install and run on Windows PowerShell

If PowerShell blocks virtualenv activation scripts, call the venv's Python directly — no activation needed:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Alternatively, allow activation for the current PowerShell session only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## Install and run on macOS / Linux

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000/` for the landing page and `http://127.0.0.1:5000/platform` for the platform page.

The briefing form validates input and displays a confirmation message on success; no data is stored or sent.

## Put it online with Render (free)

1. Create a free account at `https://github.com` and push this folder to a new repository. `.venv` is ignored by `.gitignore`, so it will not be uploaded.
2. Create a free account at `https://render.com` and choose **New + → Blueprint**.
3. Connect your GitHub repository. Render reads `render.yaml`, installs `requirements.txt`, and starts the site with Gunicorn.
4. Once the deploy finishes, share the generated `https://...onrender.com` URL for `/` and `/platform`.

`render.yaml` uses `gunicorn`, which is installed only on Linux via the environment marker in `requirements.txt`, so local Windows installs stay unchanged.
