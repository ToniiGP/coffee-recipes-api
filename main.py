from fastapi import FastAPI, HTTPException, Depends 
from fastapi.security import OAuth2PasswordBearer
from database import initialize_db, get_connection 
from models import UserRegister, UserLogin, RecipeCreate
from auth import hash_password, verify_password, create_token, decode_token 

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


@app.on_event("startup")
def startup(): 
    initialize_db()


@app.get("/")
def root(): 
    return{"message" : "coffee api is running"}


def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = decode_token(token)
    if payload is None: 
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return payload 

@app.post("/register") 
def register(user: UserRegister): 
    if not user.username or not user.password: 
        raise HTTPException(status_code=400,detail="Username and password can not be empty")
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM users WHERE username = ?", (user.username,))
    existing_user = cursor.fetchone()
    if existing_user: 
        raise HTTPException(status_code=400, detail="Username already exists")
    
    hashed = hash_password(user.password)
    cursor.execute("INSERT INTO users(username, password) VALUES (?, ?)", (user.username, hashed))
    
    conn.commit()
    conn.close()
    
    return{"message" : "user registered succesfully!"}


@app.post("/login")
def login(user: UserLogin): 
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ?", (user.username,))
    db_user = cursor.fetchone()
    conn.close() 
    
    if db_user is None: 
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    if not verify_password(user.password, db_user["password"]): 
        raise HTTPException(status_code=401, detail="Invalid credentials") 
    
    token = create_token({"sub" : str(db_user["id"])})
    return{"access token" : token, "token_type" : "bearer"}


    