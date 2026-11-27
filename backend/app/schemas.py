from pydantic import BaseModel, HttpUrl, Field
from typing import Optional, List

class WebsiteRequest(BaseModel):
    url: HttpUrl

class MultiWebsitRequest(BaseModel):
    urls: list[HttpUrl] = Field(min_length=1, max_length=20)

class WebsiteResponse(BaseModel):
    url: str
    status: str
    status_code: Optional[int] = None
    response_time_ms: Optional[float] = None
    error: Optional[str] = None

class MultiWebsiteResponse(BaseModel):
    results: List[WebsiteResponse]
    total: int
    
