from fastapi import FastAPI
from app.database import engine, Base
from app.routers import auth, users

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Backend API",
    description="带MySQL数据库的Python后端项目",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(users.router)


@app.get("/")
def root():
    return {"message": "API服务运行中"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
