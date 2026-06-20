import os 
from dotenv import load_dotenv
from pymongo import MongoClient
from bson.objectid import ObjectId
load_dotenv()

MONGO_DB_URL=os.getenv("MONGO_DB_URL")

client=MongoClient(MONGO_DB_URL)
 
todo_db=client.todo_db

users=todo_db.users
usersDetails=todo_db.usersDetails
folders=todo_db.folders
todos=todo_db.todos
