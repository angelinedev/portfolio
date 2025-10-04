from fastapi import FastAPI, APIRouter, HTTPException
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
import os
import logging
from pathlib import Path
from typing import List

# Import our models and database
from models import Portfolio, ContactMessage, ContactMessageCreate, PortfolioUpdate
from database import PortfolioDatabase, ContactDatabase
from seed_data import ANGELINE_PORTFOLIO_DATA

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Create the main app without a prefix
app = FastAPI(title="Angeline's Portfolio API", version="1.0.0")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Initialize database flag
_db_initialized = False

async def init_database():
    """Initialize database with Angeline's portfolio data if not exists"""
    global _db_initialized
    if not _db_initialized:
        existing_portfolio = await PortfolioDatabase.get_portfolio()
        if not existing_portfolio:
            await PortfolioDatabase.create_portfolio(ANGELINE_PORTFOLIO_DATA)
            logging.info("Database initialized with Angeline's portfolio data")
        _db_initialized = True

# Portfolio Routes
@api_router.get("/")
async def root():
    return {"message": "Angeline's Portfolio API", "status": "active"}

@api_router.get("/portfolio", response_model=Portfolio)
async def get_portfolio():
    """Get complete portfolio data"""
    await init_database()
    portfolio = await PortfolioDatabase.get_portfolio()
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    return portfolio

@api_router.put("/portfolio")
async def update_portfolio(portfolio_update: PortfolioUpdate):
    """Update portfolio data"""
    await init_database()
    update_data = portfolio_update.dict(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No data to update")
    
    success = await PortfolioDatabase.update_portfolio(update_data)
    if not success:
        raise HTTPException(status_code=500, detail="Failed to update portfolio")
    
    return {"message": "Portfolio updated successfully"}

@api_router.get("/portfolio/skills")
async def get_skills():
    """Get skills only"""
    await init_database()
    skills = await PortfolioDatabase.get_skills()
    return {"skills": skills}

@api_router.get("/portfolio/projects")
async def get_projects():
    """Get projects only"""
    await init_database()
    projects = await PortfolioDatabase.get_projects()
    return {"projects": projects}

@api_router.get("/portfolio/experience")
async def get_experience():
    """Get experience only"""
    await init_database()
    experience = await PortfolioDatabase.get_experience()
    return {"experience": experience}

# Contact Routes
@api_router.post("/contact")
async def submit_contact_message(message: ContactMessageCreate):
    """Submit a contact form message"""
    try:
        message_id = await ContactDatabase.create_message(message.dict())
        return {"message": "Message sent successfully", "id": str(message_id)}
    except Exception as e:
        logging.error(f"Error creating contact message: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to send message")

@api_router.get("/contact/messages", response_model=List[ContactMessage])
async def get_contact_messages():
    """Get all contact messages (admin only)"""
    try:
        messages = await ContactDatabase.get_all_messages()
        return messages
    except Exception as e:
        logging.error(f"Error fetching messages: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to fetch messages")

@api_router.put("/contact/messages/{message_id}")
async def update_message_status(message_id: str, status: str):
    """Update message status"""
    if status not in ["new", "read", "replied"]:
        raise HTTPException(status_code=400, detail="Invalid status")
    
    try:
        success = await ContactDatabase.update_message_status(message_id, status)
        if not success:
            raise HTTPException(status_code=404, detail="Message not found")
        return {"message": "Status updated successfully"}
    except HTTPException:
        raise  # Re-raise HTTPExceptions as-is
    except Exception as e:
        logging.error(f"Error updating message status: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to update status")

# Include the router in the main app
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
