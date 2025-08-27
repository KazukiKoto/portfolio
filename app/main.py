from fastapi import FastAPI, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import re
import httpx
from app.models import Project, sample_projects

app = FastAPI(title="Portfolio Backend")

# Allow frontend to fetch data (replace with your GitHub Pages URL)
origins = [
    "https://KazukiKoto.github.io",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Email validation regex
EMAIL_REGEX = re.compile(r"[^@]+@[^@]+\.[^@]+")

# Optional reCAPTCHA secret
RECAPTCHA_SECRET = "YOUR_RECAPTCHA_SECRET_KEY"  # replace or leave empty if not using

# --- Projects API ---
@app.get("/projects")
def get_projects():
    return sample_projects

# --- Contact Form API ---
@app.post("/contact")
async def contact(
    name: str = Form(...),
    email: str = Form(...),
    message: str = Form(...),
    recaptcha: str = Form(None)
):
    # Basic validation
    if len(name.strip()) < 2:
        raise HTTPException(status_code=400, detail="Invalid name")
    if not EMAIL_REGEX.match(email):
        raise HTTPException(status_code=400, detail="Invalid email")
    if len(message.strip()) < 10 or len(message.strip()) > 1000:
        raise HTTPException(status_code=400, detail="Message length invalid")

    # Optional reCAPTCHA verification
    if RECAPTCHA_SECRET and recaptcha:
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                "https://www.google.com/recaptcha/api/siteverify",
                data={"secret": RECAPTCHA_SECRET, "response": recaptcha}
            )
        result = resp.json()
        if not result.get("success"):
            raise HTTPException(status_code=400, detail="Captcha failed")

    # TODO: Store in DB or send email
    return {"success": True, "msg": f"Thanks {name}, I’ll get back to you!"}
