import json
import requests
from fastapi import HTTPException

class OfflineSyncService:
    def sync_requests(self, queued_requests: list, base_url: str = "http://localhost:8000"):
        results = []
        for req in queued_requests:
            endpoint = req["endpoint"]
            data = req["data"]
            method = req.get("method", "POST")
            try:
                if method == "POST":
                    response = requests.post(f"{base_url}{endpoint}", json=data)
                elif method == "PUT":
                    response = requests.put(f"{base_url}{endpoint}", json=data)
                response.raise_for_status()
                results.append({"endpoint": endpoint, "status": "success", "response": response.json()})
            except requests.RequestException as e:
                results.append({"endpoint": endpoint, "status": "failed", "error": str(e)})
        return results