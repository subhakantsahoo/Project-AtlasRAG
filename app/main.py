from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database.database import Database
from app.routers.user_router import router as user_router
@asynccontextmanager
async def lifespan(app:FastAPI):

    #Startup
    await Database.connect_db()

    yield

    #Shutdown
    await Database.close_db()
    

app = FastAPI(
    title="AtlasRAG API",
    lifespan=lifespan,
)

app.include_router(user_router,prefix="/api")

@app.get("/")
async def home():
    return {"message": "AtlasRAG Backend Running"}

@app.get("/health")
async def health_check():   
    return {"status": "healthy"}

