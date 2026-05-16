from sqlalchemy.orm import Session
import models, schemas, auth


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = auth.get_password_hash(user.password)
    db_user = models.User(email=user.email, password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_avatar(db: Session, email: str, url: str):
    user = get_user_by_email(db, email)
    user.avatar_url = url
    db.commit()
    return user


def confirm_email(db: Session, email: str):
    user = get_user_by_email(db, email)
    user.confirmed = True
    db.commit()


def get_contacts(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return (
        db.query(models.Contact)
        .filter(models.Contact.owner_id == user_id)
        .offset(skip)
        .limit(limit)
        .all()
    )


def create_contact(db: Session, contact: schemas.ContactCreate, user_id: int):
    db_contact = models.Contact(**contact.model_dump(), owner_id=user_id)
    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return db_contact
