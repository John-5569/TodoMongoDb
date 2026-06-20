from fastapi import APIRouter,Header,HTTPException
from schemas import Todo,TodoUpdate,Folder,TodoDelete
from database import todos
from token_utils import verify_token
from bson import ObjectId


router = APIRouter(prefix="/todo", tags=["todo-operations"])

@router.post("/create")
def create(todo:Todo,authorization:str=Header(None)):

    if not authorization or not authorization.startswith("Bearer"):
        raise HTTPException(401,"Invalid token")
    
    token=authorization.split(" ")[1]

    user=verify_token(token)
    
    if user["role"] not in ["user", "admin"]:
        raise HTTPException(401,"Invalid Access")
    
    todos.insert_one({"folderId":ObjectId(todo.folderId),"description":todo.description})
    return {"message":"Todo Created"}

@router.delete("/delete")
def delete(todo:TodoDelete,authorization:str=Header(None)):

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401,"Invalid token")
    
    token=authorization.split(" ")[1]

    user=verify_token(token)
    
    if user["role"] not in ["user", "admin"]:
        raise HTTPException(401,"Invalid Access")
    todos.delete_one({"_id":ObjectId(todo.id)})

    return {"message":"Todo Deleted"}

@router.put("/update")
def update(todo:TodoUpdate,authorization:str=Header(None)):

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401,"Invalid token")
    
    token=authorization.split(" ")[1]

    user=verify_token(token)
    
    if user["role"] not in ["user", "admin"]:
        raise HTTPException(401,"Invalid Access")
    
    todos.update_one({"_id":ObjectId(todo.id)},{"$set":{"description":todo.description}})

    return {"message":"Description updated."}

@router.get("/get")
def get(folder:Folder,authorization:str=Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(401,"Invalid token")
    
    token=authorization.split(" ")[1]

    user=verify_token(token)
    
    if user["role"] not in ["user", "admin"]:
        raise HTTPException(401,"Invalid Access")
    
    data=list(todos.find({"folderId":folder.id}))
    for i in data:
        i["_id"]=str(i["_id"])
    return data


    