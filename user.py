from fastapi import APIRouter,Header,HTTPException
from schemas import UserDetails 
from token_utils import verify_token
from database import usersDetails
from bson import ObjectId

router=APIRouter(prefix="/user" , tags=["users-operations"])

@router.put("/update")
def update(userdetails:UserDetails,authorization:str=Header(None)):
    if not authorization or not authorization.startswith("Bearer"):
        raise HTTPException(401,"Invalid acess.")
    token=authorization.split(" ")[1]

    user = verify_token(token)

    if user["role"] not in ["user","admin"]:
        raise HTTPException(401,"Unauthorized user.")
    usersDetails.update_one({"userId":ObjectId(userdetails.userId)},
                            {"$set":{
                                "fullName":userdetails.fullName,
                                "dob":userdetails.dob,
                                "gender":userdetails.gender,
                                "profession":userdetails.profession,
                                "bio":userdetails.bio,
                                "status":userdetails.status
                            }})

    return {"message":"updated succesfully."}

@router.get("/get")
def get(userdetails:UserDetails,authorization:str=Header(None)):
    if not authorization or not authorization.startswith("Bearer"):
        raise HTTPException(401,"Invalid Token")
    token = authorization.split(" ")[1]

    user=verify_token(token)

    if user["role"] not in ["user","admin"]:
        raise HTTPException(401,"Invalid access.")
    
    data=usersDetails.find_one({"userId":ObjectId(userdetails.userId)})
    data["_id"]=str(data["_id"])
    data["userId"]=str(data["userId"])
    return data



    
