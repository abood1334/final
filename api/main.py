"""
Main FastAPI Application
كشف الهجمات السيبرانية مع البلوك تشين والإشعارات
"""
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import logging
import sys
from pathlib import Path

# Add api directory to path for local imports
api_dir = Path(__file__).parent
if str(api_dir) not in sys.path:
    sys.path.insert(0, str(api_dir))

# Setup project path using shared utility
from utils import setup_project_path
setup_project_path(__file__)

from routes import health, prediction, detection
from dependencies import startup_services, shutdown_services

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="🛡️ Cyber Attack Detection System",
    version="2.0.0",
    description="""
    نظام كشف الهجمات السيبرانية بالذكاء الاصطناعي
    
    **المميزات:**
    - 🤖 كشف الهجمات بالذكاء الاصطناعي (Hybrid Model: SOM + Autoencoder + DBN)
    - ⛓️ تسجيل الهجمات على البلوك تشين
    - 📧 إشعارات تلقائية بالبريد الإلكتروني
    - 📊 إحصائيات وتحليلات في الوقت الفعلي
    
    **الـ Endpoints:**
    - `/api/v1/predict` - تنبؤ بسيط
    - `/api/v1/detect` - كشف الهجمات الكامل
    - `/api/v1/attacks` - قائمة الهجمات
    - `/api/v1/stats` - الإحصائيات
    """,
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS - للسماح بالوصول من المتصفح
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # في الإنتاج، حدد النطاقات المسموحة
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
static_path = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=str(static_path)), name="static")

# Dashboard route
@app.get("/dashboard")
async def dashboard():
    """عرض لوحة التحكم"""
    return FileResponse(static_path / "index.html")

# Include routers
app.include_router(health.router, prefix="/api/v1", tags=["Health"])  # ✅ إضافة prefix
app.include_router(prediction.router, prefix="/api/v1", tags=["Prediction"])
app.include_router(detection.router, prefix="/api/v1", tags=["Detection & Attacks"])

# Startup/Shutdown events
@app.on_event("startup")
async def startup():
    """تهيئة جميع الخدمات عند بدء الـ API"""
    logger.info("=" * 60)
    logger.info("🚀 Starting Cyber Attack Detection System API")
    logger.info("=" * 60)
    await startup_services()
    logger.info("✅ API is ready!")
    logger.info("🎨 Dashboard: http://localhost:8000/dashboard")
    logger.info("📚 API Docs: http://localhost:8000/docs")
    logger.info("=" * 60)

@app.on_event("shutdown")
async def shutdown():
    """إغلاق جميع الخدمات بشكل آمن"""
    logger.info("🛑 Shutting down API...")
    await shutdown_services()
    logger.info("👋 Goodbye!")

if __name__ == "__main__":
    import uvicorn
    
    print("""
    ╔═══════════════════════════════════════════════════════════╗
    ║   🛡️  Cyber Attack Detection System API  🛡️             ║
    ║                                                           ║
    ║   Version: 2.0.0                                         ║
    ║   Port: 8000                                             ║
    ║                                                           ║
    ║   🎨 Dashboard: http://localhost:8000/dashboard          ║
    ║   📚 API Docs:  http://localhost:8000/docs               ║
    ╚═══════════════════════════════════════════════════════════╝
    """)
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info",
        access_log=True
    )