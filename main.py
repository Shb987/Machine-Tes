from fastapi import FastAPI 
import sqlite3  
from pydantic import BaseModel, EmailStr


app = FastAPI(title = 'User Registration' )

con = sqlite3.connect('Users.db')
cur = con.cursor()

cur.execute(""" 
    CREATE TABLE IF NOT EXISTS userdetails(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    password TEXT NOT NULL)""")

con.commit()
con.close()

class userdetails(BaseModel):
    name:str
    email: EmailStr
    password:str

@app.post("/Register")
def register_user(user:userdetails):
    con = sqlite3.connect('Users.db')
    cur = con.cursor()
    cur.execute(""" 
            INSERT INTO userdetails(name,email,password)
            values(?,?,?)""",
            (user.name,user.email,user.password))
    con.commit()
    con.close()

    return{'message':'User registered Successfully'}
