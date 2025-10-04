#!/usr/bin/env python3
"""
Additional Backend API Tests for Data Persistence and Edge Cases
"""

import asyncio
import aiohttp
import json
from datetime import datetime

BACKEND_URL = "https://artfolio-hub-3.preview.emergentagent.com/api"

class AdditionalAPITester:
    def __init__(self):
        self.session = None
        self.test_results = []
        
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
    
    async def test_data_persistence(self):
        """Test that data persists across requests"""
        try:
            # First, get current portfolio data
            async with self.session.get(f"{BACKEND_URL}/portfolio") as response:
                if response.status == 200:
                    original_data = await response.json()
                    original_summary = original_data["personal"]["summary"]
                    
                    # Update the summary
                    test_summary = f"Test persistence - {datetime.now().isoformat()}"
                    update_data = {
                        "personal": {
                            "name": original_data["personal"]["name"],
                            "title": original_data["personal"]["title"],
                            "location": original_data["personal"]["location"],
                            "email": original_data["personal"]["email"],
                            "phone": original_data["personal"]["phone"],
                            "linkedin": original_data["personal"]["linkedin"],
                            "summary": test_summary
                        }
                    }
                    
                    # Update portfolio
                    async with self.session.put(
                        f"{BACKEND_URL}/portfolio",
                        json=update_data,
                        headers={"Content-Type": "application/json"}
                    ) as update_response:
                        if update_response.status == 200:
                            # Verify the change persisted
                            async with self.session.get(f"{BACKEND_URL}/portfolio") as verify_response:
                                if verify_response.status == 200:
                                    updated_data = await verify_response.json()
                                    if updated_data["personal"]["summary"] == test_summary:
                                        self.log_test("Data Persistence", "PASS", "Portfolio update persisted correctly")
                                        
                                        # Restore original summary
                                        restore_data = {
                                            "personal": {
                                                "name": original_data["personal"]["name"],
                                                "title": original_data["personal"]["title"],
                                                "location": original_data["personal"]["location"],
                                                "email": original_data["personal"]["email"],
                                                "phone": original_data["personal"]["phone"],
                                                "linkedin": original_data["personal"]["linkedin"],
                                                "summary": original_summary
                                            }
                                        }
                                        await self.session.put(
                                            f"{BACKEND_URL}/portfolio",
                                            json=restore_data,
                                            headers={"Content-Type": "application/json"}
                                        )
                                    else:
                                        self.log_test("Data Persistence", "FAIL", "Portfolio update did not persist")
                                else:
                                    self.log_test("Data Persistence", "FAIL", f"Failed to verify update: {verify_response.status}")
                        else:
                            self.log_test("Data Persistence", "FAIL", f"Failed to update portfolio: {update_response.status}")
                else:
                    self.log_test("Data Persistence", "FAIL", f"Failed to get original portfolio: {response.status}")
        except Exception as e:
            self.log_test("Data Persistence", "ERROR", str(e))
    
    async def test_contact_message_persistence(self):
        """Test that contact messages persist and can be retrieved"""
        try:
            # Submit a test message
            test_message = {
                "name": "Test Persistence User",
                "email": "test.persistence@example.com",
                "subject": "Data Persistence Test",
                "message": f"Testing message persistence at {datetime.now().isoformat()}"
            }
            
            async with self.session.post(
                f"{BACKEND_URL}/contact",
                json=test_message,
                headers={"Content-Type": "application/json"}
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    message_id = data["id"]
                    
                    # Retrieve all messages and verify our message exists
                    async with self.session.get(f"{BACKEND_URL}/contact/messages") as get_response:
                        if get_response.status == 200:
                            messages = await get_response.json()
                            found_message = None
                            for msg in messages:
                                if msg.get("id") == message_id or msg.get("_id") == message_id:
                                    found_message = msg
                                    break
                            
                            if found_message:
                                if (found_message["name"] == test_message["name"] and 
                                    found_message["email"] == test_message["email"]):
                                    self.log_test("Contact Message Persistence", "PASS", f"Message persisted with ID: {message_id}")
                                else:
                                    self.log_test("Contact Message Persistence", "FAIL", "Message data doesn't match")
                            else:
                                self.log_test("Contact Message Persistence", "FAIL", f"Message with ID {message_id} not found")
                        else:
                            self.log_test("Contact Message Persistence", "FAIL", f"Failed to retrieve messages: {get_response.status}")
                else:
                    self.log_test("Contact Message Persistence", "FAIL", f"Failed to submit message: {response.status}")
        except Exception as e:
            self.log_test("Contact Message Persistence", "ERROR", str(e))
    
    async def test_large_data_handling(self):
        """Test handling of large data in contact messages"""
        try:
            # Create a large message (but reasonable size)
            large_message = "This is a test of handling larger messages. " * 100  # ~4KB message
            
            test_data = {
                "name": "Large Data Test User",
                "email": "large.data.test@example.com",
                "subject": "Large Data Handling Test",
                "message": large_message
            }
            
            async with self.session.post(
                f"{BACKEND_URL}/contact",
                json=test_data,
                headers={"Content-Type": "application/json"}
            ) as response:
                if response.status == 200:
                    data = await response.json()
                    self.log_test("Large Data Handling", "PASS", f"Large message handled successfully, ID: {data['id']}")
                else:
                    self.log_test("Large Data Handling", "FAIL", f"Failed to handle large message: {response.status}")
        except Exception as e:
            self.log_test("Large Data Handling", "ERROR", str(e))
    
    async def test_concurrent_requests(self):
        """Test handling of concurrent requests"""
        try:
            # Create multiple concurrent requests
            tasks = []
            for i in range(5):
                task = self.session.get(f"{BACKEND_URL}/portfolio/skills")
                tasks.append(task)
            
            responses = await asyncio.gather(*tasks, return_exceptions=True)
            
            success_count = 0
            for i, response in enumerate(responses):
                if isinstance(response, Exception):
                    continue
                if response.status == 200:
                    success_count += 1
                await response.close()
            
            if success_count == 5:
                self.log_test("Concurrent Requests", "PASS", f"All {success_count} concurrent requests succeeded")
            else:
                self.log_test("Concurrent Requests", "FAIL", f"Only {success_count}/5 concurrent requests succeeded")
                
        except Exception as e:
            self.log_test("Concurrent Requests", "ERROR", str(e))
    
    async def test_invalid_object_id_handling(self):
        """Test handling of invalid ObjectId formats"""
        try:
            invalid_ids = ["invalid", "123", "not-an-objectid", ""]
            
            for invalid_id in invalid_ids:
                async with self.session.put(
                    f"{BACKEND_URL}/contact/messages/{invalid_id}?status=read"
                ) as response:
                    # Should return 500 for invalid ObjectId format (MongoDB error)
                    if response.status in [400, 422, 500]:
                        continue  # Expected error response
                    else:
                        self.log_test("Invalid ObjectId Handling", "FAIL", f"Unexpected status {response.status} for invalid ID: {invalid_id}")
                        return
            
            self.log_test("Invalid ObjectId Handling", "PASS", "All invalid ObjectIds handled appropriately")
                        
        except Exception as e:
            self.log_test("Invalid ObjectId Handling", "ERROR", str(e))
    
    async def run_additional_tests(self):
        """Run all additional tests"""
        print("=" * 60)
        print("ADDITIONAL BACKEND API TESTS")
        print("=" * 60)
        
        test_methods = [
            self.test_data_persistence,
            self.test_contact_message_persistence,
            self.test_large_data_handling,
            self.test_concurrent_requests,
            self.test_invalid_object_id_handling
        ]
        
        for test_method in test_methods:
            await test_method()
            await asyncio.sleep(0.5)
        
        self.print_summary()
    
    def print_summary(self):
        """Print test results summary"""
        print("\n" + "=" * 60)
        print("ADDITIONAL TESTS SUMMARY")
        print("=" * 60)
        
        passed = len([r for r in self.test_results if r["status"] == "PASS"])
        failed = len([r for r in self.test_results if r["status"] == "FAIL"])
        errors = len([r for r in self.test_results if r["status"] == "ERROR"])
        total = len(self.test_results)
        
        print(f"Total Tests: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {failed}")
        print(f"Errors: {errors}")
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
                "ERROR": "🔥"
            }.get(result["status"], "❓")
            print(f"  {status_symbol} {result['test']}: {result['details']}")

async def main():
    """Main test runner"""
    async with AdditionalAPITester() as tester:
        await tester.run_additional_tests()

if __name__ == "__main__":
    asyncio.run(main())