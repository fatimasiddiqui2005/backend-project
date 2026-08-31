from fastapi import FastAPI, Depends , HTTPException
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.auth.security import ( hash_password, verify_password,create_access_token,verify_access_token)
from app.database.connection import engine, Base, get_db
from app.database import models
from app.schemas import ProfileCreate, UserCreate

app = FastAPI(
    title="ProfileAI API",
    description="AI-powered professional profile backend",
    version="1.0.0"
)
Base.metadata.create_all(bind=engine)
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    user_id = verify_access_token(token)

    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    user = db.query(models.users).filter(
        models.users.id == user_id
    ).first()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user
@app.get("/")
def root():
    return {
        "message": "ProfileAI API is running!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/database-test")
def database_test():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        return {
            "database": "connected",
            "result": result.scalar()
        }

@app.post("/register")
def register_user(user : UserCreate , db: Session = Depends(get_db)):

     existing_user = db.query(models.users).filter(models.users.email == user.email).first()

     if existing_user:
          raise HTTPException(status_code=400 ,detail="user already exists")

     new_user = models.users(email = user.email, password_hash = hash_password(user.password))
     db.add(new_user)
     db.commit()
     db.refresh(new_user)
     return{"meassasge":"user crested successfully",
            "email":new_user.email,
            "user_id":new_user.id}

@app.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    existing_user = db.query(models.users).filter(
        models.users.email == form_data.username
    ).first()

    if existing_user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    if not verify_password(
        form_data.password,
        existing_user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(existing_user.id)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
                                   
@app.post("/profiles")
def create_profile(
    profile: ProfileCreate,
    db: Session = Depends(get_db),
    current_user: models.users = Depends(get_current_user)
):
    new_profile = models.Profile(
        user_id=current_user.id,
        name=profile.name,
        headline=profile.headline,
        bio=profile.bio
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return {
        "message": "Profile created successfully",
        "id": new_profile.id,
        "user_id": current_user.id,
        "profile": {
            "name": new_profile.name,
            "headline": new_profile.headline,
            "bio": new_profile.bio
        }
    }
@app.get("/profiles")
def get_profiles(db : Session = Depends(get_db)):
    profile = db.query(models.Profile).all()

    return profile
@app.get("/profiles/{profile_id}")
def get_profile(
    profile_id: int,
    db: Session = Depends(get_db),
    current_user: models.users = Depends(get_current_user)
):
    profile = db.query(models.Profile).filter(
        models.Profile.id == profile_id,
        models.Profile.user_id == current_user.id
    ).first()

    if profile is None:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return profile
@app.put("/profiles/{profile_id}")
def update_profile(
    profile_id: int,
    profile_data: ProfileCreate,
    db: Session = Depends(get_db),
    current_user: models.users = Depends(get_current_user)
):
    profile = db.query(models.Profile).filter(
        models.Profile.id == profile_id,
        models.Profile.user_id == current_user.id
    ).first()

    if profile is None:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    profile.name = profile_data.name
    profile.headline = profile_data.headline
    profile.bio = profile_data.bio

    db.commit()
    db.refresh(profile)

    return {
        "message": "Profile updated successfully",
        "profile": profile
    }
@app.delete("/profiles/{profile_id}")
def delete_profile(
    profile_id: int,
    db: Session = Depends(get_db),
    current_user: models.users = Depends(get_current_user)
):
    profile = db.query(models.Profile).filter(
        models.Profile.id == profile_id,
        models.Profile.user_id == current_user.id
    ).first()

    if profile is None:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    db.delete(profile)
    db.commit()

    return {
        "message": "Profile deleted successfully"
    }