"""Synthetic local API smoke tests. No network or production data."""
import asyncio
import importlib.util
import json
from pathlib import Path

import httpx

source = Path(__file__).resolve().parents[1] / "code/main.py"
spec = importlib.util.spec_from_file_location("labs_demo_api", source)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
CASES = json.loads("[[\"GET\",\"/verify/BATCH-9021\",null,200],[\"GET\",\"/verify/UNKNOWN\",null,404]]")

async def main():
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=module.app), base_url="http://testserver") as client:
        for method, path, body, expected_status in CASES:
            response = await client.request(method, path, json=body)
            assert response.status_code == expected_status, (method, path, response.status_code, response.text)
            assert response.headers.get("X-Vitharn-Demo") == "synthetic"
            response.json()
            print("PASS", method, path, expected_status)

    print("PASS 2 API cases")

if __name__ == "__main__":
    asyncio.run(main())
