#!/usr/bin/env python3
"""
FastAPI server for BDD Test Generator
Provides REST API endpoints for generating BDD tests
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl
import asyncio
from main import BDDTestGenerator
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Dynamic BDD Test Generator API",
    description="Generate Gherkin BDD scenarios for websites with hover interactions",
    version="1.0.0"
)

class URLRequest(BaseModel):
    url: HttpUrl

class BDDResponse(BaseModel):
    url: str
    gherkin_content: str
    filename: str

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Dynamic BDD Test Generator API",
        "version": "1.0.0",
        "endpoints": {
            "generate": "/generate-bdd",
            "health": "/health"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "bdd-test-generator"}

@app.post("/generate-bdd", response_model=BDDResponse)
async def generate_bdd_tests(request: URLRequest):
    """
    Generate BDD tests for a given URL
    
    Args:
        request: URLRequest containing the target URL
        
    Returns:
        BDDResponse with generated Gherkin content
    """
    try:
        url = str(request.url)
        logger.info(f"Generating BDD tests for URL: {url}")
        
        generator = BDDTestGenerator()
        gherkin_content = await generator.generate_tests(url)
        
        # Generate filename
        from urllib.parse import urlparse
        domain = urlparse(url).netloc.replace('.', '_')
        filename = f"hover_tests_{domain}.feature"
        
        return BDDResponse(
            url=url,
            gherkin_content=gherkin_content,
            filename=filename
        )
        
    except Exception as e:
        logger.error(f"Error generating BDD tests: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to generate BDD tests: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)