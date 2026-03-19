from fastapi import FastAPI

app = FastAPI(
  title="CRM API",
  description="API for client management, service orders, and billing.",
  version="1.0.0"
)

@app.get("/")
async def root():
    return {"message": "Welcome to the CRM API!"}