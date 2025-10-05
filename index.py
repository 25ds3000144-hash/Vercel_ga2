from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import numpy as np

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Allow all origins
    allow_methods=["POST"],   # Allow only POST
    allow_headers=["*"],
)

class AnalyticsRequest(BaseModel):
    regions: list
    threshold_ms: int

def get_telemetry():
    # Replace with real data later if you want
    return [
        {'region': 'amer', 'latency': 175, 'uptime': 0.98},
        {'region': 'amer', 'latency': 183, 'uptime': 0.96},
        {'region': 'amer', 'latency': 190, 'uptime': 0.99},
        {'region': 'emea', 'latency': 130, 'uptime': 0.97},
        {'region': 'emea', 'latency': 210, 'uptime': 0.95},
        {'region': 'emea', 'latency': 182, 'uptime': 0.96},
        {'region': 'emea', 'latency': 170, 'uptime': 0.98},
    ]

@app.post("/metrics")
async def metrics(req: AnalyticsRequest):
    data = get_telemetry()
    response = {}
    threshold = req.threshold_ms
    for region in req.regions:
        region_data = [d for d in data if d['region'] == region]
        latencies = [d['latency'] for d in region_data]
        uptimes = [d['uptime'] for d in region_data]
        breaches = sum(1 for l in latencies if l > threshold)
        metrics = {
            "avg_latency": round(float(np.mean(latencies)), 2) if latencies else None,
            "p95_latency": round(float(np.percentile(latencies, 95)), 2) if latencies else None,
            "avg_uptime": round(float(np.mean(uptimes)), 4) if uptimes else None,
            "breaches": breaches
        }
        response[region] = metrics
    return response
