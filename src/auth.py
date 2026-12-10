from fastapi import Security, HTTPException
from fastapi.security import APIKeyHeader
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("TURTLE_KEY")

# gibt an, das im HTTP-Header nach einem Feld mit diesem Name gesucht wird
api_key_header = APIKeyHeader(name='X-API-Key')

def verify_api_key(api_key: str = Security(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")
    return api_key