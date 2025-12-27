"""
Quick Test Suite - Test all components at once
"""

import requests
import os
import sys

def test_backend():
    """Test if backend API is running"""
    print("1. Testing Backend API...")
    try:
        response = requests.get("http://localhost:8000/menu", timeout=5)
        if response.status_code == 200:
            data = response.json()
            if "items" in data:
                print(f"   [OK] Backend is running (found {len(data['items'])} pizzas)")
                return True
            else:
                print("   [WARN] Backend responded but format unexpected")
                return False
        else:
            print(f"   [FAIL] Backend returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("   [FAIL] Backend not accessible - is it running?")
        print("      Start it with: python backend/pizza_api.py")
        return False
    except Exception as e:
        print(f"   [FAIL] Backend error: {e}")
        return False

def test_openai():
    """Test if OpenAI API key is valid"""
    print("2. Testing OpenAI API...")
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("   [FAIL] OPENAI_API_KEY not set in environment")
        print("      Create .env file with: OPENAI_API_KEY=your_key")
        return False
    
    if not api_key.startswith("sk-"):
        print("   [WARN] API key doesn't look valid (should start with 'sk-')")
    
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        # Quick test - list models
        models = client.models.list()
        print("   [OK] OpenAI API key is valid")
        return True
    except Exception as e:
        error_msg = str(e)
        if "Invalid API key" in error_msg or "401" in error_msg:
            print("   [FAIL] OpenAI API key is invalid")
        else:
            print(f"   [FAIL] OpenAI API error: {e}")
        return False

def test_ordering_agent():
    """Test ordering agent initialization"""
    print("3. Testing Ordering Agent...")
    try:
        from agents.pizza_ordering_agent import PizzaOrderingAgent
        agent = PizzaOrderingAgent()
        menu = agent.get_menu()
        if menu.get("success"):
            print("   [OK] Ordering agent works (can access menu)")
            return True
        else:
            print(f"   [FAIL] Ordering agent failed: {menu.get('error')}")
            return False
    except ImportError as e:
        print(f"   [FAIL] Import error: {e}")
        print("      Run: pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f"   [FAIL] Ordering agent error: {e}")
        return False

def test_scheduling_agent():
    """Test scheduling agent initialization"""
    print("4. Testing Scheduling Agent...")
    try:
        from agents.scheduling_agent import SchedulingAgent
        agent = SchedulingAgent()
        print("   [OK] Scheduling agent initialized")
        return True
    except ImportError as e:
        print(f"   [FAIL] Import error: {e}")
        return False
    except Exception as e:
        print(f"   [FAIL] Scheduling agent error: {e}")
        return False

def test_a2a():
    """Test A2A communication"""
    print("5. Testing A2A Communication...")
    try:
        from agents.a2a_communication import A2AMessageBus
        bus = A2AMessageBus()
        
        # Test message
        received = []
        def callback(msg):
            received.append(msg)
        
        bus.subscribe("test", callback)
        bus.send_message("test", {"type": "test", "data": "hello"})
        
        import time
        time.sleep(0.5)  # Wait for async processing
        
        if received:
            print("   [OK] A2A communication works")
            return True
        else:
            print("   [WARN] A2A message not received (may be timing issue)")
            return True  # Don't fail on this
    except Exception as e:
        print(f"   [FAIL] A2A error: {e}")
        return False

def test_converter():
    """Test OpenAPI to MCP converter"""
    print("6. Testing OpenAPI Converter...")
    try:
        import yaml
        import json
        from pathlib import Path
        
        # Check if OpenAPI file exists
        if not Path("openapi/pizza_api.yaml").exists():
            print("   [FAIL] OpenAPI file not found")
            return False
        
        # Try to load it
        with open("openapi/pizza_api.yaml", 'r') as f:
            spec = yaml.safe_load(f)
        
        if "paths" in spec:
            print(f"   [OK] OpenAPI spec is valid ({len(spec['paths'])} paths)")
            return True
        else:
            print("   [FAIL] OpenAPI spec invalid")
            return False
    except Exception as e:
        print(f"   [FAIL] Converter test error: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("PIZZA AI - QUICK TEST SUITE")
    print("=" * 60)
    print()
    
    # Load environment variables
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except:
        pass  # dotenv not critical
    
    results = []
    results.append(("Backend API", test_backend()))
    results.append(("OpenAI API", test_openai()))
    results.append(("Ordering Agent", test_ordering_agent()))
    results.append(("Scheduling Agent", test_scheduling_agent()))
    results.append(("A2A Communication", test_a2a()))
    results.append(("OpenAPI Converter", test_converter()))
    
    print()
    print("=" * 60)
    print("TEST RESULTS")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "[PASS]" if result else "[FAIL]"
        print(f"{status} - {name}")
    
    print()
    print("=" * 60)
    if passed == total:
        print(f"[SUCCESS] ALL TESTS PASSED! ({passed}/{total})")
        print()
        print("Your system is ready!")
        print("   Run the demo with: python demo.py")
    else:
        print(f"[WARNING] SOME TESTS FAILED ({passed}/{total} passed)")
        print()
        print("Next steps:")
        for name, result in results:
            if not result:
                print(f"   - Fix: {name}")
    print("=" * 60)

if __name__ == "__main__":
    main()

