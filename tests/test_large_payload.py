import time
import requests
import json
import random

def test_large_payload(count=100000):
    print(f"Generating {count} numbers...")
    numbers = [random.uniform(1, 1000) for _ in range(count)]
    
    payload = {"numbers": numbers}
    
    print(f"Sending request with {count} items...")
    start_time = time.time()
    
    try:
        response = requests.post("http://localhost:8000/add", json=payload)
        response.raise_for_status()
        result = response.json()
        
        end_time = time.time()
        duration = end_time - start_time
        
        print(f"Success!")
        print(f"Time taken: {duration:.4f} seconds")
        print(f"Result: {result['result']}")
        print(f"Count processed: {result['count']}")
        
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")

if __name__ == "__main__":
    # Test with 100,000 numbers first
    test_large_payload(100000)
    
    # Uncomment to test with 1 million (might hit default JSON body limits or timeout)
    # test_large_payload(1000000)
