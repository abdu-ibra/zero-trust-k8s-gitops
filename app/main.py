import time
from fastapi import FastAPI, Response
from prometheus_client import generate_latest, Counter, Histogram

app = FastAPI(title="abdu-auth-api")

# Define Prometheus metrics
REQUEST_COUNT = Counter(
    "http_requests_total", 
    "Total HTTP Requests", 
    ["method", "endpoint", "http_status"]
)
REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds", 
    "HTTP Request Duration", 
    ["method", "endpoint"]
)

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/metrics")
def get_metrics():
    return Response(generate_latest(), media_type="text/plain")

@app.get("/auth")
def authenticate():
    start_time = time.time()
    
    # Simulate database lookup latency
    time.sleep(0.05)
    
    REQUEST_COUNT.labels("GET", "/auth", 200).inc()
    REQUEST_LATENCY.labels("GET", "/auth").observe(time.time() - start_time)
    
    return {"token": "secure-jwt-token", "user": "abdu-dev"}