#!/usr/bin/env python3
"""
Comprehensive Backend API Tests for Angeline's Portfolio Application
Tests all API endpoints with positive and negative test cases
"""

import asyncio
import aiohttp
import json
import os
from datetime import datetime
from typing import Dict, Any, List

# Get backend URL from frontend environment
BACKEND_URL = "https://artfolio-hub-3.preview.emergentagent.com/api"

class PortfolioAPITester:
    def __init__(self):
        self.session = None
        self.test_results = []
        self.contact_message_id = None
        
    async def __aenter__(self):
        self.session = aiohttp.ClientSession()
        return self
        
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    def log_test(self, test_name: str, status: str, details: str = ""):
        """Log test results"""
        result = {
            "test": test_name,
            "status": status,
            "details": details,
            "timestamp": datetime.now().isoformat()
        }
        self.test_results.append(result)
        print(f"[{status}] {test_name}: {details}")
    
    async def test_health_check(self):
        """Test GET /api/ - Health check endpoint"""
        try:
            async with self.session.get(f"{BACKEND_URL}/") as response:
                if response.status == 200:
                    data = await response.json()
                    if "message" in data and "status" in data:
                        self.log_test("Health Check", "PASS", f"API is active: {data}")
                    else:
                        self.log_test("Health Check", "FAIL", f"Invalid response format: {data}")
                else:
                    self.log_test("Health Check", "FAIL", f"Status: {response.status}")
        except Exception as e:
            self.log_test("Health Check", "ERROR", str(e))
    
    async def test_get_portfolio(self):
        """Test GET /api/portfolio - Get complete portfolio data"""
        try:
            async with self.session.get(f"{BACKEND_URL}/portfolio") as response:
                if response.status == 200:
                    data = await response.json()
                    # Validate portfolio structure
                    required_fields = ["personal", "skills", "projects", "experience", "education", "certifications"]
                    missing_fields = [field for field in required_fields if field not in data]
                    
                    if not missing_fields:
                        # Validate personal info
                        personal = data.get("personal", {})
                        if "name" in personal and "email" in personal:
                            self.log_test("Get Portfolio", "PASS", f"Portfolio data retrieved with {len(data.get('projects', []))} projects")
                        else:
                            self.log_test("Get Portfolio", "FAIL", "Missing personal info fields")
                    else:
                        self.log_test("Get Portfolio", "FAIL", f"Missing fields: {missing_fields}")
                else:
                    self.log_test("Get Portfolio", "FAIL", f"Status: {response.status}")
        except Exception as e:
            self.log_test("Get Portfolio", "ERROR", str(e))
    
    async def test_get_skills(self):
        """Test GET /api/portfolio/skills - Get skills only"""
        try:
            async with self.session.get(f"{BACKEND_URL}/portfolio/skills") as response:
                if response.status == 200:
                    data = await response.json()
                    if "skills" in data and isinstance(data["skills"], list):
                        skills_count = len(data["skills"])
                        # Validate skill structure
                        if skills_count > 0:
                            first_skill = data["skills"][0]
                            if "category" in first_skill and "items" in first_skill and "level" in first_skill:
                                self.log_test("Get Skills", "PASS", f"Retrieved {skills_count} skill categories")
                            else:
                                self.log_test("Get Skills", "FAIL", "Invalid skill structure")
                        else:
                            self.log_test("Get Skills", "FAIL", "No skills found")
                    else:
                        self.log_test("Get Skills", "FAIL", f"Invalid response format: {data}")
                else:
                    self.log_test("Get Skills", "FAIL", f"Status: {response.status}")
        except Exception as e:
            self.log_test("Get Skills", "ERROR", str(e))
    
    async def test_get_projects(self):
        """Test GET /api/portfolio/projects - Get projects only"""
        try:
            async with self.session.get(f"{BACKEND_URL}/portfolio/projects") as response:
                if response.status == 200:
                    data = await response.json()
                    if "projects" in data and isinstance(data["projects"], list):
                        projects_count = len(data["projects"])
                        if projects_count > 0:
                            first_project = data["projects"][0]
                            required_fields = ["id", "title", "description", "technologies"]
                            if all(field in first_project for field in required_fields):
                                self.log_test("Get Projects", "PASS", f"Retrieved {projects_count} projects")
                            else:
                                self.log_test("Get Projects", "FAIL", "Invalid project structure")
                        else:
                            self.log_test("Get Projects", "FAIL", "No projects found")
                    else:
                        self.log_test("Get Projects", "FAIL", f"Invalid response format: {data}")
                else:
                    self.log_test("Get Projects", "FAIL", f"Status: {response.status}")
        except Exception as e:
            self.log_test("Get Projects", "ERROR", str(e))
    
    async def test_get_experience(self):
        """Test GET /api/portfolio/experience - Get experience only"""
        try:
            async with self.session.get(f"{BACKEND_URL}/portfolio/experience") as response:
                if response.status == 200:
                    data = await response.json()
                    if "experience" in data and isinstance(data["experience"], list):
                        experience_count = len(data["experience"])
                        if experience_count > 0:
                            first_exp = data["experience"][0]
                            required_fields = ["id", "title", "company", "duration"]
                            if all(field in first_exp for field in required_fields):
                                self.log_test("Get Experience", "PASS", f"Retrieved {experience_count} experience entries")
                            else:
                                self.log_test("Get Experience", "FAIL", "Invalid experience structure")
                        else:
                            self.log_test("Get Experience", "FAIL", "No experience found")
                    else:
                        self.log_test("Get Experience", "FAIL", f"Invalid response format: {data}")
                else:
                    self.log_test("Get Experience", "FAIL", f"Status: {response.status}")
        except Exception as e:
            self.log_test("Get Experience", "ERROR", str(e))
    
    async def test_update_portfolio_valid(self):
        """Test PUT /api/portfolio - Update portfolio with valid data"""
        try:
            update_data = {
                "personal": {
                    "name": "Angeline Hephzibah J",
                    "title": "Senior Full-Stack Developer & Game Designer",
                    "location": "Chennai, Tamil Nadu, India",
                    "email": "angelinehephzibahj@gmail.com",
                    "phone": "877833114",
                    "linkedin": "in/angeline-h",
                    "summary": "Updated summary - Experienced tech professional with expertise in full-stack development."
                }
            }
            
            async with self.session.put(
                f"{BACKEND_URL}/portfolio",
                json=update_data,
                headers={"Content-Type": "application/json"}
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    if "message" in data and "successfully" in data["message"].lower():
                        self.log_test("Update Portfolio Valid", "PASS", "Portfolio updated successfully")
                    else:
                        self.log_test("Update Portfolio Valid", "FAIL", f"Unexpected response: {data}")
                else:
                    text = await response.text()
                    self.log_test("Update Portfolio Valid", "FAIL", f"Status: {response.status}, Response: {text}")
        except Exception as e:
            self.log_test("Update Portfolio Valid", "ERROR", str(e))
    
    async def test_update_portfolio_empty(self):
        """Test PUT /api/portfolio - Update portfolio with empty data"""
        try:
            async with self.session.put(
                f"{BACKEND_URL}/portfolio",
                json={},
                headers={"Content-Type": "application/json"}
            ) as response:
                if response.status == 400:
                    self.log_test("Update Portfolio Empty", "PASS", "Correctly rejected empty update")
                else:
                    self.log_test("Update Portfolio Empty", "FAIL", f"Expected 400, got {response.status}")
        except Exception as e:
            self.log_test("Update Portfolio Empty", "ERROR", str(e))
    
    async def test_submit_contact_message_valid(self):
        """Test POST /api/contact - Submit valid contact message"""
        try:
            contact_data = {
                "name": "John Smith",
                "email": "john.smith@example.com",
                "subject": "Portfolio Inquiry",
                "message": "I'm interested in discussing potential collaboration opportunities."
            }
            
            async with self.session.post(
                f"{BACKEND_URL}/contact",
                json=contact_data,
                headers={"Content-Type": "application/json"}
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    if "message" in data and "id" in data:
                        self.contact_message_id = data["id"]
                        self.log_test("Submit Contact Valid", "PASS", f"Message submitted with ID: {data['id']}")
                    else:
                        self.log_test("Submit Contact Valid", "FAIL", f"Invalid response format: {data}")
                else:
                    text = await response.text()
                    self.log_test("Submit Contact Valid", "FAIL", f"Status: {response.status}, Response: {text}")
        except Exception as e:
            self.log_test("Submit Contact Valid", "ERROR", str(e))
    
    async def test_submit_contact_message_invalid_email(self):
        """Test POST /api/contact - Submit contact message with invalid email"""
        try:
            contact_data = {
                "name": "Jane Doe",
                "email": "invalid-email",
                "subject": "Test Subject",
                "message": "Test message"
            }
            
            async with self.session.post(
                f"{BACKEND_URL}/contact",
                json=contact_data,
                headers={"Content-Type": "application/json"}
            ) as response:
                if response.status == 422:  # Validation error
                    self.log_test("Submit Contact Invalid Email", "PASS", "Correctly rejected invalid email")
                else:
                    self.log_test("Submit Contact Invalid Email", "FAIL", f"Expected 422, got {response.status}")
        except Exception as e:
            self.log_test("Submit Contact Invalid Email", "ERROR", str(e))
    
    async def test_submit_contact_message_missing_fields(self):
        """Test POST /api/contact - Submit contact message with missing fields"""
        try:
            contact_data = {
                "name": "Test User",
                "email": "test@example.com"
                # Missing subject and message
            }
            
            async with self.session.post(
                f"{BACKEND_URL}/contact",
                json=contact_data,
                headers={"Content-Type": "application/json"}
            ) as response:
                if response.status == 422:  # Validation error
                    self.log_test("Submit Contact Missing Fields", "PASS", "Correctly rejected missing fields")
                else:
                    self.log_test("Submit Contact Missing Fields", "FAIL", f"Expected 422, got {response.status}")
        except Exception as e:
            self.log_test("Submit Contact Missing Fields", "ERROR", str(e))
    
    async def test_get_contact_messages(self):
        """Test GET /api/contact/messages - Get all contact messages"""
        try:
            async with self.session.get(f"{BACKEND_URL}/contact/messages") as response:
                if response.status == 200:
                    data = await response.json()
                    if isinstance(data, list):
                        messages_count = len(data)
                        if messages_count > 0:
                            first_message = data[0]
                            required_fields = ["name", "email", "subject", "message", "status"]
                            if all(field in first_message for field in required_fields):
                                self.log_test("Get Contact Messages", "PASS", f"Retrieved {messages_count} messages")
                            else:
                                self.log_test("Get Contact Messages", "FAIL", "Invalid message structure")
                        else:
                            self.log_test("Get Contact Messages", "PASS", "No messages found (empty list)")
                    else:
                        self.log_test("Get Contact Messages", "FAIL", f"Expected list, got: {type(data)}")
                else:
                    text = await response.text()
                    self.log_test("Get Contact Messages", "FAIL", f"Status: {response.status}, Response: {text}")
        except Exception as e:
            self.log_test("Get Contact Messages", "ERROR", str(e))
    
    async def test_update_message_status_valid(self):
        """Test PUT /api/contact/messages/{id}?status=read - Update message status"""
        if not self.contact_message_id:
            self.log_test("Update Message Status Valid", "SKIP", "No message ID available")
            return
            
        try:
            async with self.session.put(
                f"{BACKEND_URL}/contact/messages/{self.contact_message_id}?status=read"
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    if "message" in data and "successfully" in data["message"].lower():
                        self.log_test("Update Message Status Valid", "PASS", "Message status updated successfully")
                    else:
                        self.log_test("Update Message Status Valid", "FAIL", f"Unexpected response: {data}")
                else:
                    text = await response.text()
                    self.log_test("Update Message Status Valid", "FAIL", f"Status: {response.status}, Response: {text}")
        except Exception as e:
            self.log_test("Update Message Status Valid", "ERROR", str(e))
    
    async def test_update_message_status_invalid(self):
        """Test PUT /api/contact/messages/{id}?status=invalid - Update with invalid status"""
        if not self.contact_message_id:
            self.log_test("Update Message Status Invalid", "SKIP", "No message ID available")
            return
            
        try:
            async with self.session.put(
                f"{BACKEND_URL}/contact/messages/{self.contact_message_id}?status=invalid"
            ) as response:
                if response.status == 400:
                    self.log_test("Update Message Status Invalid", "PASS", "Correctly rejected invalid status")
                else:
                    self.log_test("Update Message Status Invalid", "FAIL", f"Expected 400, got {response.status}")
        except Exception as e:
            self.log_test("Update Message Status Invalid", "ERROR", str(e))
    
    async def test_update_message_status_nonexistent(self):
        """Test PUT /api/contact/messages/nonexistent?status=read - Update nonexistent message"""
        try:
            fake_id = "507f1f77bcf86cd799439011"  # Valid ObjectId format but nonexistent
            async with self.session.put(
                f"{BACKEND_URL}/contact/messages/{fake_id}?status=read"
            ) as response:
                if response.status == 404:
                    self.log_test("Update Message Status Nonexistent", "PASS", "Correctly returned 404 for nonexistent message")
                else:
                    self.log_test("Update Message Status Nonexistent", "FAIL", f"Expected 404, got {response.status}")
        except Exception as e:
            self.log_test("Update Message Status Nonexistent", "ERROR", str(e))
    
    async def run_all_tests(self):
        """Run all API tests"""
        print("=" * 60)
        print("ANGELINE'S PORTFOLIO API COMPREHENSIVE TESTS")
        print("=" * 60)
        
        # Test sequence
        test_methods = [
            self.test_health_check,
            self.test_get_portfolio,
            self.test_get_skills,
            self.test_get_projects,
            self.test_get_experience,
            self.test_update_portfolio_valid,
            self.test_update_portfolio_empty,
            self.test_submit_contact_message_valid,
            self.test_submit_contact_message_invalid_email,
            self.test_submit_contact_message_missing_fields,
            self.test_get_contact_messages,
            self.test_update_message_status_valid,
            self.test_update_message_status_invalid,
            self.test_update_message_status_nonexistent
        ]
        
        for test_method in test_methods:
            await test_method()
            await asyncio.sleep(0.5)  # Small delay between tests
        
        # Print summary
        self.print_summary()
    
    def print_summary(self):
        """Print test results summary"""
        print("\n" + "=" * 60)
        print("TEST RESULTS SUMMARY")
        print("=" * 60)
        
        passed = len([r for r in self.test_results if r["status"] == "PASS"])
        failed = len([r for r in self.test_results if r["status"] == "FAIL"])
        errors = len([r for r in self.test_results if r["status"] == "ERROR"])
        skipped = len([r for r in self.test_results if r["status"] == "SKIP"])
        total = len(self.test_results)
        
        print(f"Total Tests: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {failed}")
        print(f"Errors: {errors}")
        print(f"Skipped: {skipped}")
        print(f"Success Rate: {(passed/total)*100:.1f}%")
        
        if failed > 0 or errors > 0:
            print("\nFAILED/ERROR TESTS:")
            for result in self.test_results:
                if result["status"] in ["FAIL", "ERROR"]:
                    print(f"  - {result['test']}: {result['details']}")
        
        print("\nDETAILED RESULTS:")
        for result in self.test_results:
            status_symbol = {
                "PASS": "✅",
                "FAIL": "❌", 
                "ERROR": "🔥",
                "SKIP": "⏭️"
            }.get(result["status"], "❓")
            print(f"  {status_symbol} {result['test']}: {result['details']}")

async def main():
    """Main test runner"""
    async with PortfolioAPITester() as tester:
        await tester.run_all_tests()

if __name__ == "__main__":
    asyncio.run(main())