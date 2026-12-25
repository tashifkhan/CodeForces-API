from core.runtime import RequestBudgetMiddleware
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from routes import badges, contests, docs, heatmap, legacy, profile, rating, stats, summary, topics
from routes.docs_shared import add_docs_headers
from config import Config
from core.analytics import AnalyticsMiddleware
from core.middleware import CacheRateLimitMiddleware

app = FastAPI(
    title=Config.TITLE,
    description=Config.DESCRIPTION,
    version=Config.VERSION,
)

# Last added runs first. CORS stays outermost so 504s and cache hits carry it.
app.add_middleware(CacheRateLimitMiddleware, platform="codeforces")
app.add_middleware(RequestBudgetMiddleware)
# Outside the cache so cache hits and 429s are counted; inside CORS.
app.add_middleware(AnalyticsMiddleware, api="codeforces", wait=True)
app.add_middleware(
    CORSMiddleware,
    allow_origins=Config.CORS_ALLOW_ORIGINS,
    allow_credentials=Config.CORS_ALLOW_CREDENTIALS,
    allow_methods=Config.CORS_ALLOW_METHODS,
    allow_headers=Config.CORS_ALLOW_HEADERS,
)

add_docs_headers(app)
app.include_router(docs.router)
app.include_router(profile.router)
app.include_router(stats.router)
app.include_router(contests.router)
app.include_router(rating.router)
app.include_router(heatmap.router)
app.include_router(topics.router)
app.include_router(badges.router)
app.include_router(summary.router)
app.include_router(legacy.router)

if __name__ == '__main__':
    uvicorn.run("app:app", 
                host=Config.get_host(), 
                port=Config.get_port(), 
                reload=Config.RELOAD if Config.is_dev() else False)
