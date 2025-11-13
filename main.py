from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.session import engine
from app.models import base

# Create database tables
base.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Shipping Management System")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Import and include routers
from app.api.routes import ship_routes, oil_routes, contract_routes, penalty_routes

app.include_router(ship_routes.router, prefix="/api/v1/ships", tags=["ships"])
app.include_router(oil_routes.router, prefix="/api/v1/oil", tags=["oil"])
app.include_router(contract_routes.router, prefix="/api/v1/contracts", tags=["contracts"])
app.include_router(penalty_routes.router, prefix="/api/v1/penalties", tags=["penalties"])

@app.get("/")
async def root():
    return {"message": "Welcome to Shipping Management System API"}
