import time
import asyncio
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def benchmark_api(iterations=1000):
    start_time = time.time()
    for _ in range(iterations):
        client.post("/add", json={"numbers": [1, 2, 3, 4, 5]})
    end_time = time.time()
    
    total_time = end_time - start_time
    rps = iterations / total_time
    print(f"API Benchmark: {iterations} requests in {total_time:.4f}s")
    print(f"Requests Per Second: {rps:.2f}")

if __name__ == "__main__":
    print("Starting benchmark...")
    benchmark_api()
