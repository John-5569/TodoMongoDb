from fastapi import APIRouter, Depends, HTTPException, status, Request, Body
from schemas import User
from database import todo_db,users,usersDetails
from token_utils import generate_token,create_access_token
from password_utils import hash_password,verify_password
from email_utils import send_verification_email
from bson import ObjectId

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register")
def register(user:User):
    
    exist=todo_db.users.find_one({"email":user.email})
    
    if exist:
        raise HTTPException(400,"Email is already Exist.")
    
    token=generate_token()

    data={
        "email":user.email,
        "password":hash_password(user.password),
        "role":"user",
        "isverified":False,
        "token":token
    }
    
    result=users.insert_one(data)
    userId = result.inserted_id 
    user_data={
        "userId":userId,
        "fullName":None,
        "dob":None,
        "gender":None,
        "profession":None,
        "bio":None,
        "status":None
        }
    usersDetails.insert_one(user_data)
    
    send_verification_email(user.email,token)

    return {"message":"user created verify the email."}

@router.post("/verify-email")
def verify_email(token):
    user=todo_db.users.find_one({"token":token})

    if not user:t
        raise HTTPException(400,"Invalid token")

    todo_db.users.update_one({"token":token},{"$set":{"isverified":True,"token":None}})

    return {"message":"Verifired"}

@router.post("/login")
def login(user:User):
    exist=todo_db.users.find_one({"email":user.email})

    if not exist:
        raise HTTPException(401,"Invalid Credentials.")
    
    if not verify_password(user.password,exist["password"]):
        raise HTTPException(401,"Invalid Credentials.")
    
    if not exist["isverified"]:d
        raise HTTPException(403,"verify the email.")
    
    return {
        "access_token":create_access_token({"sub":exist["email"],"role":exist["role"]})
    }


