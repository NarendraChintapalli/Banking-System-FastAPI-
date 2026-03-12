from fastapi import FastAPI
from database.db import engine, Base

from routers.account_router import router as account_router
from routers.admin_router import router as admin_router

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Banking API is running"}


# include routers
app.include_router(account_router)
app.include_router(admin_router)