from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "mysecret$22110924"

ALGORITHM = "HS256"

def create_access_token(username: str):

    expire = datetime.now() + timedelta(hours=2)

    payload = {
        "sub": username,
        "exp": expire
    }

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)