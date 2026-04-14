from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="PT Henwa Internasional Logistik API",
    description="Sistem Operasional Ekspor Impor",
    version="1.0.0"
)

# CORS - izinkan frontend Netlify akses backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Ganti dengan URL Netlify nanti
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers (akan ditambahkan bertahap)
# from routers import auth, shipments, documents, notifications, reports
# app.include_router(auth.router,          prefix="/auth",          tags=["Auth"])
# app.include_router(shipments.router,     prefix="/shipments",     tags=["Shipments"])
# app.include_router(documents.router,     prefix="/documents",     tags=["Documents"])
# app.include_router(notifications.router, prefix="/notifications", tags=["Notifications"])
# app.include_router(reports.router,       prefix="/reports",       tags=["Reports"])

@app.get("/")
def root():
    return {
        "app": "PT Henwa Internasional Logistik",
        "status": "running",
        "version": "1.0.0"
    }
