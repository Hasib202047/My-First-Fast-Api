from sqlalchemy.orm import Session

from models.user import User

from utils.jwt import create_access_token

from utils.auth import verify_password, hash_password


def login(db: Session, username: str, password: str):

    user = db.query(User).filter(
        User.username == username
    ).first()

    if not user:
        return None

    if not verify_password(password, user.password):
        return None

    token = create_access_token(user.username)

    return token

def signup(db, username, password):

    existing_user = db.query(User).filter(
        User.username == username
    ).first()

    if existing_user:
        return None

    user = User(
        username=username,
        password=hash_password(password)
    )

    db.add(user)

    db.commit()

    db.refresh(user)

    return user