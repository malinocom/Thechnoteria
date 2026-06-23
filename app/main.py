from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.core.config import settings
from app.routers import admin, api, auth, web
from app.utils import fa_money

app = FastAPI(title=settings.APP_NAME, debug=settings.DEBUG)

allowed_hosts = ["*"] if settings.ALLOWED_HOSTS == "*" else [h.strip() for h in settings.ALLOWED_HOSTS.split(",")]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_hosts,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")
templates.env.filters["money"] = fa_money
app.state.templates = templates

app.include_router(auth.router)
app.include_router(web.router)
app.include_router(api.router)
app.include_router(admin.router)


@app.exception_handler(404)
async def not_found(request: Request, exc):
    return templates.TemplateResponse(request=request, name="404.html", context={"request": request, "current_user": None}, status_code=404)


@app.get("/health", response_class=HTMLResponse)
async def health():
    return "OK"
