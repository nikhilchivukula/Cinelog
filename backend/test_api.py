"""
Simple API test script.
Run after backend is started: uvicorn app.main:app --reload

Usage:
    python test_api.py
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    print("Testing /health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}\n")

def test_empty_dashboard():
    print("Testing /api/dashboard/stats (should be empty)...")
    response = requests.get(f"{BASE_URL}/api/dashboard/stats")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}\n")

def test_create_entry():
    print("Testing POST /api/entries (create entry from natural language)...")
    print("Note: This requires:")
    print("  1. Ollama running (ollama serve)")
    print("  2. Phi-4-mini model (ollama pull phi4:mini)")
    print("  3. Valid TMDB_API_KEY in .env\n")
    
    payload = {
        "text": "I watched Inception on Netflix last night, absolutely loved it! 9/10"
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/entries",
            json=payload,
            timeout=30
        )
        print(f"Status: {response.status_code}")
        print(f"Response: {json.dumps(response.json(), indent=2)}\n")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}\n")
        print("This is expected if Ollama or TMDb is not properly configured.\n")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("CineLog API Test")
    print("=" * 60 + "\n")
    
    test_health()
    test_empty_dashboard()
    success = test_create_entry()
    
    if success:
        print("✓ All basic tests passed!")
    else:
        print("⚠ Some tests failed (expected if services not configured)")
