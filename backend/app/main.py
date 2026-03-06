from fastapi import FastAPI

# Create FastAPI app instance
app = FastAPI(title="Portfolio Intelligence Dashboard API")

# Define a simple health check endpoint
@app.get("/health")
def health_check():
    return {"status": "ok"}