from fastapi import FastAPI
from app.monitor import check_website , check_multiple_websites
from app.schemas import WebsiteRequest, WebsiteResponse,MultiWebsitRequest,MultiWebsiteResponse

app = FastAPI(
    title="Website Availability Monitor",
    description="Monitor website availability and response times",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "website Monitor API is running"}

@app.post("/monitor", response_model=WebsiteResponse)
def monitor_website(data: WebsiteRequest):
    result = check_website(str(data.url))
    return result

@app.post("/monitor/bulk", response_model=MultiWebsiteResponse)
def monitor_multiple_websites(data: MultiWebsitRequest):
    urls = [str(url) for url in data.urls]

    results = check_multiple_websites(urls)

    return {
        "results": results,
        "total": len(results)
    }
