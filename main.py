from fastapi import FastAPI, HTTPException
from scraper import get_menu_details
from pydantic import BaseModel
app = FastAPI(title="DoorDash Menu API")
class RequestModel(BaseModel):
    url: str
@app.get("/")
def home():
    return {"message": "API Working 🚀"}
@app.post("/scrape")
def scrape(request: RequestModel):
    url = request.url
    if not url.startswith("https://www.doordash.com/store/"):
        raise HTTPException(status_code=400, detail="❌ Invalid URL format. DoorDash store URL required.")
    url = url.split("?")[0].split("#")[0]  # Clean URL
    result = get_menu_details(url)
    return result
