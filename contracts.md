# Portfolio Backend Integration Contracts

## Overview
Convert the portfolio from mock data to a fully functional backend with MongoDB storage, API endpoints, and dynamic content management.

## Database Models

### 1. Portfolio Model
```python
class Portfolio:
    - _id: ObjectId
    - personal_info: PersonalInfo
    - skills: List[Skill]
    - projects: List[Project]
    - experience: List[Experience]
    - education: List[Education]
    - certifications: List[Certification]
    - created_at: datetime
    - updated_at: datetime
```

### 2. Contact Messages Model
```python
class ContactMessage:
    - _id: ObjectId
    - name: str
    - email: str
    - subject: str
    - message: str
    - status: str (new/read/replied)
    - created_at: datetime
```

## API Endpoints

### Portfolio Management
- `GET /api/portfolio` - Get complete portfolio data
- `PUT /api/portfolio` - Update portfolio data
- `GET /api/portfolio/skills` - Get skills only
- `GET /api/portfolio/projects` - Get projects only
- `GET /api/portfolio/experience` - Get experience only

### Contact Management
- `POST /api/contact` - Submit contact form
- `GET /api/contact/messages` - Get all messages (admin)
- `PUT /api/contact/messages/{id}` - Update message status

## Frontend Integration Changes

### Mock Data Replacement
Replace `/src/mock/portfolioData.js` usage with API calls:

1. **Data Fetching**: Create `src/services/api.js` with axios calls
2. **State Management**: Use React hooks for API data
3. **Loading States**: Add loading spinners and error handling
4. **Contact Form**: Make functional with real API submission

### Components to Update
- `Hero.js` - Fetch personal info dynamically
- `Skills.js` - Fetch skills from API
- `Projects.js` - Fetch projects with real GitHub links
- `Experience.js` - Dynamic experience data
- `Education.js` - Dynamic education and certifications
- `Contact.js` - Functional form submission with success/error feedback

## Implementation Steps
1. Create MongoDB models and schemas
2. Implement API endpoints with validation
3. Seed database with Angeline's data
4. Create API service layer in frontend
5. Update components to use APIs
6. Add loading states and error handling
7. Test all functionality

## Email Configuration (Future)
For contact form notifications:
- SMTP configuration for sending emails
- Email templates for contact confirmations
- Admin notifications for new messages