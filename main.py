from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd

app = FastAPI()

# Enable CORS for any origin
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST"],
    allow_headers=["*"],
)

@app.post("/telemetry")
async def telemetry(request: Request):
    payload = await request.json()
    regions = payload.get("regions", [])
    threshold_ms = payload.get("threshold_ms", 180)

    # Load sample telemetry data
    data = pd.read_csv("incident-metrics.csv")

    result = {}
    for region in regions:
        region_data = data[data["window"].str.contains(region)]
        if region_data.empty:
            continue
        avg_latency = region_data["latency_ms"].mean()
        p95_latency = region_data["latency_ms"].quantile(0.95)
        avg_uptime = region_data["uptime"].mean()
        breaches = (region_data["latency_ms"] > threshold_ms).sum()
        result[region] = {
            "avg_latency": avg_latency,
            "p95_latency": p95_latency,
            "avg_uptime": avg_uptime,
            "breaches": breaches
        }

    return result
