from jose import jwt,JWTError
import secrets
import os 
from datetime import datetime,timedelta
from dotenv import load_dotenv
from fastapi import HTTPException
load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30))

def generate_token():
    return secrets.token_urlsafe(32)

def create_access_token(data):
    data=data.copy()
    data["exp"]=datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    return jwt.encode(data,SECRET_KEY,algorithm=ALGORITHM)

def verify_token(token):
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        email=payload.get("sub")
        role=payload.get("role")
        if not email:
            raise HTTPException(401,"Invalid token.")
        return {"email":email,"role":role}
    except JWTError:
        raise HTTPException(401,"Invalid token or expired.")
    