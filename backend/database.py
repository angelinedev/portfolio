from motor.motor_asyncio import AsyncIOMotorClient
from models import Portfolio, ContactMessage
from datetime import datetime
import os
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

# Collections
portfolio_collection = db.portfolios
contact_collection = db.contact_messages

class PortfolioDatabase:
    
    @staticmethod
    async def get_portfolio():
        """Get the portfolio data"""
        portfolio = await portfolio_collection.find_one()
        if portfolio:
            return Portfolio(**portfolio)
        return None
    
    @staticmethod
    async def create_portfolio(portfolio_data: dict):
        """Create initial portfolio data"""
        portfolio = Portfolio(**portfolio_data)
        result = await portfolio_collection.insert_one(portfolio.dict(by_alias=True))
        return result.inserted_id
    
    @staticmethod
    async def update_portfolio(portfolio_data: dict):
        """Update portfolio data"""
        portfolio_data['updated_at'] = datetime.utcnow()
        result = await portfolio_collection.update_one(
            {},  # Update the first (and should be only) portfolio
            {"$set": portfolio_data}
        )
        return result.modified_count > 0
    
    @staticmethod
    async def get_skills():
        """Get skills only"""
        portfolio = await portfolio_collection.find_one({}, {"skills": 1})
        return portfolio.get("skills", []) if portfolio else []
    
    @staticmethod
    async def get_projects():
        """Get projects only"""
        portfolio = await portfolio_collection.find_one({}, {"projects": 1})
        return portfolio.get("projects", []) if portfolio else []
    
    @staticmethod
    async def get_experience():
        """Get experience only"""
        portfolio = await portfolio_collection.find_one({}, {"experience": 1})
        return portfolio.get("experience", []) if portfolio else []

class ContactDatabase:
    
    @staticmethod
    async def create_message(message_data: dict):
        """Create a new contact message"""
        message = ContactMessage(**message_data)
        result = await contact_collection.insert_one(message.dict(by_alias=True))
        return result.inserted_id
    
    @staticmethod
    async def get_all_messages():
        """Get all contact messages"""
        cursor = contact_collection.find().sort("created_at", -1)
        messages = await cursor.to_list(length=100)
        return [ContactMessage(**message) for message in messages]
    
    @staticmethod
    async def update_message_status(message_id: str, status: str):
        """Update message status"""
        from bson import ObjectId
        result = await contact_collection.update_one(
            {"_id": ObjectId(message_id)},
            {"$set": {"status": status}}
        )
        return result.modified_count > 0