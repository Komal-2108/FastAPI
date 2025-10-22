from fastapi import HTTPException , Response , status , Depends , APIRouter
from sqlalchemy.orm import Session
from .. import models , schemas , util
from ..database import  get_db

router = APIRouter(
     prefix="/user",
     tags=['Users']
)
@router.post("/" , status_code=status.HTTP_201_CREATED , response_model=schemas.UserOut)
def create_user(data:schemas.UserCreate ,db:Session = Depends(get_db)):

        #hash the password- data.password 
        try:
            hashed_password = util.hash(data.password)
            
            data.password = hashed_password
            
            new_user = models.User(email=data.email , password= hashed_password)

            db.add(new_user)
            db.commit()
            db.refresh(new_user)

            return new_user
        except Exception as error:
            raise HTTPException(status_code=500, detail=str(error))

@router.get("/{id}" , response_model=schemas.UserOut)
def get_user(id : int , db :Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail = f"User with this {id} not registered.")
    
    return user 



