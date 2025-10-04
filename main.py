#!/usr/bin/env python3
"""
Main entry point for the SQL Agent application.
"""

import os
import sys
from pathlib import Path
# Add the src directory to the Python path

src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from fastapi import FastAPI
from core.api import api_router

app = FastAPI(title="SQL Agent API", version="1.0.0")
app.include_router(api_router)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
