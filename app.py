from fastapi import FastAPI
import models
from database import engine
from routers import user_router, house_router

# Import routers correctly
from routers import user_router, house_router  # Correct

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Smart House Secure API")

# Include routers
app.include_router(user_router.router, prefix="/user", tags=["Users"])
app.include_router(house_router.router, prefix="/house", tags=["House"])
