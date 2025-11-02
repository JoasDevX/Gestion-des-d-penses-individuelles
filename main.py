from fastapi import FastAPI, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
from app.services.auth.dependancies import get_current_user
from app.models.user import User

from app.services.auth.router import router as auth_router
# from app.services.expenses.router import router as expenses_router
# from app.services.users.router import router as users_router

app = FastAPI(title="ExpenseTrack – Gestion des Dépenses", version="1.0.0", docs_url="/docs")

# 📁 Fichiers statiques (CSS, JS, images)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# 📁 Templates HTML
templates = Jinja2Templates(directory="app/templates")

# 🌐 Middleware CORS (utile si tu as un frontend séparé)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # à restreindre en production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🏠 Page d’accueil
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, current_user: User = Depends(get_current_user)):
    return templates.TemplateResponse("dashboard.html", {"request": request, "user": current_user})


# 🔐 Authentification
app.include_router(auth_router)

# # 💸 Dépenses
# app.include_router(expenses_router, prefix="/expenses")

# # 👤 Utilisateurs
# app.include_router(users_router, prefix="/users")