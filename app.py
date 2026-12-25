# Flask routes, security headers and demo-form validation.
import re
from flask import Flask, render_template, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

CSP = (
    "default-src 'self'; "
    "script-src 'self'; "
    "style-src 'self' https://fonts.googleapis.com; "
    "font-src 'self' https://fonts.gstatic.com; "
    "img-src 'self' data:; "
    "connect-src 'self'; "
    "form-action 'self'; "
    "base-uri 'self'; "
    "frame-ancestors 'none'"
)


@app.after_request
def security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Content-Security-Policy"] = CSP
    return response


@app.route("/", methods=["GET", "POST"])
def index():
    errors = {}
    values = {
        "full_name": "",
        "email": "",
        "organization": "",
        "scope": "Autonomous SOC",
        "summary": "",
    }
    success = False

    if request.method == "POST":
        values = {key: request.form.get(key, "").strip() for key in values}
        if len(values["full_name"]) < 2:
            errors["full_name"] = "Enter your full name."
        if not EMAIL_PATTERN.match(values["email"]):
            errors["email"] = "Enter a valid email address."
        if len(values["organization"]) < 2:
            errors["organization"] = "Enter your organization and domain."
        if len(values["summary"]) < 10:
            errors["summary"] = "Provide a short demo summary (at least 10 characters)."
        if errors:
            return render_template(
                "index.html", errors=errors, values=values, success=False
            ), 400
        success = True

    return render_template("index.html", errors=errors, values=values, success=success)


@app.route("/platform")
def platform():
    return render_template("platform.html")


if __name__ == "__main__":
    app.run(debug=False)
