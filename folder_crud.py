from fastapi import APIRouter,Header,HTTPException
from schemas import Folder,FolderUpdate,FolderCreate
from database import folders,todos
from token_utils import verify_token
from bson import ObjectId


router = APIRouter(prefix="/folder", tags=["folder-operations"])

@router.post("/create")
def create(folder:FolderCreate,authorization:str=Header(None)):

    if not authorization or not authorization.startswith("Bearer"):
        raise HTTPException(401,"Invalid token")
    
    token=authorization.split(" ")[1]

    user=verify_token(token)
    
    if user["role"] not in ["user", "admin"]:
        raise HTTPException(401,"Invalid Access")
    
    folders.insert_one({"name":folder.name,"userEmail":user["email"]})
    return {"message":"Folder Created"}

@router.delete("/delete")
def delete(folder:Folder,authorization:str=Header(None)):

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401,"Invalid token")
    
    token=authorization.split(" ")[1]

    user=verify_token(token)
    
    if user["role"] not in ["user", "admin"]:
        raise HTTPException(401,"Invalid Access")
    
    exist=folders.find_one({"_id":ObjectId(folder.id)})

    if not exist:
        return {"message":"Invalid."}
    folders.delete_one({"_id":ObjectId(folder.id)})
    todos.delete_many({"folderId":ObjectId(folder.id)})
    return {"message":"Folder Deleted"}

@router.put("/update")
def update(folder:FolderUpdate,authorization:str=Header(None)):

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401,"Invalid token")
    
    token=authorization.split(" ")[1]

    user=verify_token(token)
    
    if user["role"] not in ["user", "admin"]:
        raise HTTPException(401,"Invalid Access")
    folders.update_one({"_id":ObjectId(folder.id)},{"$set":{"folderName":folder.updateName}})

@router.get("/get")
def get(folder:Folder,authorization:str=Header(None)):

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401,"Invalid token")
    
    token=authorization.split(" ")[1]

    user=verify_token(token)
    
    if user["role"] not in ["user", "admin"]:
        raise HTTPException(401,"Invalid Access")
    exist=folders.find_one({"_id":ObjectId(folder.id)})
    exist["_id"]=str(exist["_id"])
    return exist

@router.get("/getall")
def getall(authorization:str=Header(None)):

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401,"Invalid token")
    
    token=authorization.split(" ")[1]

    user=verify_token(token)
    
    if user["role"] not in ["user", "admin"]:
        raise HTTPException(401,"Invalid Access")
    
    data= list(folders.find({"userEmail":user["email"]}))
    for folder in data:
        folder["_id"]=str(folder["_id"])
    
    return data

    
@router.get("/get-todos")
def get_todos(folder:Folder,authorization:str=Header(None)):
    
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401,"Invalid token")
    
    token=authorization.split(" ")[1]

    user=verify_token(token)
    
    if user["role"] not in ["user", "admin"]:
        raise HTTPException(401,"Invalid Access")

    data= list(todos.find({"folderId":ObjectId(folder.id)}))
    for todo in data:
        todo["_id"]=str(todo["_id"])
        todo["folderId"] = str(todo["folderId"])
    
    return data
    
