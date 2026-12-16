from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.models.application import Application, User
from app.schemas.application import ApplicationResponse, ApplicationCreate, ApplicationUpdate, HomeApplicationResponse
from app.api.deps import get_current_user
from app.db import get_db

router = APIRouter(prefix="/applications", tags=["applications"])

@router.get("/api/home", response_model=HomeApplicationResponse)
def home(current_user = Depends(get_current_user), db: Session = Depends(get_db)):
    applications = db.query(Application).filter(Application.user_id == current_user.id).all()
    total = len(applications)
    if total == 0:
        replies = 0
    else:
        replies = len[a for a in applications if a.status in ["interviewing", "offer"]] / total
    rejections = len[a for a in applications if a.status == "rejected"]
    return {
        "stats": {
            "totalApplications": total, 
            "replyRate": replies,
            "rejections": rejections
        },
        "applications": applications
    }

@router.post("/api/create", response_model=ApplicationResponse, status_code=status.HTTP_201_CREATED)
def create(application: ApplicationCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    app = Application(application.user_id = current_user.user_id, company_name=application.company_name, position = application.position, 
    date_applied = application.date_applied, status = application.status, incoming_phone = application.incoming_phone,
    incoming_interview = application.incoming_interview, notes = application.notes)
    db.add(app)
    db.commit()
    db.refresh(app)
    return app

@router.patch("api/update/{id}", response_model: ApplicationResponse)
def update(id: int, application: ApplicationUpdate, current_user= Depends(get_current_user), db: Session = Depends(get_db)):
    app = db.query(Application).filter(Application.id == id, Application.user_id == current_user.id).first()
    if not app:
        raise HTTPException(status_code=404)
    #only updates the fields that are set
    updated_application = application.model_dump(exclude_unset=True)
    for key, value in updated_application.items():
        #setattr read what was inside the application and set it to the value
        setattr(app, key, value)
    db.commit()
    db.refresh(app)
    return app

@router.delete("api/delete/{id}", response_model: ApplicationResponse)
def delete(id: int, current_user= Depends(get_current_user), db: Session = Depends(get_db)):
    app = db.query(Application).filter(Application.id == id, Application.user_id == current_user.id).first()
    db.delete(app)
    db.commit()
    db.refresh(app)
    #
    return app

@router.get("api/sort")
def sort(current_user = Depends(get_current_user), db: Session = Depends(get_db)):

    app = db.query(Application).filter(Application.user_id = Application.user_id, Application.status != "rejected", Application.incoming_phone >= date.today(), or_(Application.incoming_phone >= date.today(), Application.incoming_interview >= date.today()))
    events = []
    for a in app:
        events.append(a.status)
    events.sort(key=lambda x: x.incoming_phone)
    events.sort(key=lambda x: x.incoming_interview)
    return {
        "events": events
    }

