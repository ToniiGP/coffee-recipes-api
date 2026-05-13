from fastapi import FastApi, HTTPException, Depends 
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

 