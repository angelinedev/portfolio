from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional
from datetime import datetime
from bson import ObjectId

# Custom ObjectId type for Pydantic v2
class PyObjectId(ObjectId):
    @classmethod
    def __get_validators__(cls):
        yield cls.validate
    
    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError('Invalid ObjectId')
        return ObjectId(v)
    
    @classmethod
    def __get_pydantic_json_schema__(cls, field_schema):
        field_schema.update(type='string')
        return field_schema

# Portfolio Sub-models
class PersonalInfo(BaseModel):
    name: str
    title: str
    location: str
    email: EmailStr
    phone: str
    linkedin: str
    summary: str

class Skill(BaseModel):
    category: str
    items: List[str]
    level: int = Field(..., ge=0, le=100)

class Project(BaseModel):
    id: int
    title: str
    description: str
    technologies: List[str]
    features: List[str]
    github_link: Optional[str] = None
    demo_link: Optional[str] = None
    duration: str
    institution: str
    category: str
    bg_color: str

class Experience(BaseModel):
    id: int
    title: str
    company: str
    location: str
    duration: str
    description: str
    type: str

class Education(BaseModel):
    id: int
    degree: str
    institution: str
    location: str
    duration: str
    gpa: str
    description: Optional[str] = None

class Certification(BaseModel):
    name: str
    institution: str
    year: str

# Main Portfolio Model
class Portfolio(BaseModel):
    id: Optional[PyObjectId] = Field(default_factory=PyObjectId, alias="_id")
    personal: PersonalInfo
    skills: List[Skill]
    projects: List[Project]
    experience: List[Experience]
    education: List[Education]
    certifications: List[Certification]
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

# Contact Message Model
class ContactMessage(BaseModel):
    id: Optional[PyObjectId] = Field(default_factory=PyObjectId, alias="_id")
    name: str
    email: EmailStr
    subject: str
    message: str
    status: str = Field(default="new")  # new, read, replied
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

# Request Models
class ContactMessageCreate(BaseModel):
    name: str
    email: EmailStr
    subject: str
    message: str

class PortfolioUpdate(BaseModel):
    personal: Optional[PersonalInfo] = None
    skills: Optional[List[Skill]] = None
    projects: Optional[List[Project]] = None
    experience: Optional[List[Experience]] = None
    education: Optional[List[Education]] = None
    certifications: Optional[List[Certification]] = None