from typing import  List , Optional
from fastapi import  HTTPException , Response , status , Depends , APIRouter
from sqlalchemy import func 
from sqlalchemy.orm import Session
from .. import models , schemas , oauth2
from ..database import engine  , get_db

router=APIRouter(
     prefix="/posts",
     tags=['posts']
)

@router.get("/", response_model=List[schemas.PostOut])
async def get_posts(db:Session = Depends(get_db) , limit : int = 10 , skip :int = 0 , search:Optional[str] = "" ):
    # cursor.execute("""SELECT * FROM posts""")
    # posts = cursor.fetchall()
    # print(limit)
    results = db.query(models.Post ,func.count(models.Vote.post_id).label("votes")).join(models.Vote , models.Vote.post_id == models.Post.id , isouter = True).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()

   
    # posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()

    return results

@router.post("/" , status_code=status.HTTP_201_CREATED  , response_model=schemas.Post)
def create_posts(post : schemas.PostCreate , db:Session = Depends(get_db) ,curr_user:int = Depends(oauth2.get_current_user)):
#    cursor.execute("""INSERT INTO posts(title , message , published) VALUES(%s, %s , %s) RETURNING *""" , (post.title, post.message , post.published))

#    new_post = cursor.fetchone()
#    conn.commit()
    print(curr_user.id)
    new_post = models.Post(owner_id=curr_user.id , **post.dict())

    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post

@router.get("/{id}" , response_model=schemas.PostOut)
def get_post(id:int ,  db:Session = Depends(get_db)):
    # cursor.execute("""SELECT * FROM posts WHERE id = %s""" , (str(id),))
    # post = cursor.fetchone()
    
    # post = db.query(models.Post).filter(models.Post.id == id).first()

    post =  db.query(models.Post ,func.count(models.Vote.post_id).label("votes")).join(models.Vote , models.Vote.post_id == models.Post.id , isouter = True).group_by(models.Post.id).filter(models.Post.id == id).first()
    
    if not post:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN , detail=f"post with id: {id} was not found")
        
    return post

@router.delete("/{id}" , status_code = status.HTTP_204_NO_CONTENT )
def delete_post(id:int  ,  db:Session = Depends(get_db) ,curr_user:int = Depends(oauth2.get_current_user)):
    # cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *""",(str(id),))
    # post = cursor.fetchone()
    # conn.commit()
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    if post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = f"post with id {id} doesn't exist")
    
    if post.owner_id != curr_user.id:
         raise HTTPException(status_code = status.HTTP_403_FORBIDDEN , detail = f"Invalid user")
    post_query.delete(synchronize_session = False)
    db.commit()
   
    return Response(status_code = status.HTTP_204_NO_CONTENT)

@router.put("/{id}" , response_model=schemas.Post)
def update_post(id:int , post: schemas.PostCreate  , db:Session = Depends(get_db) ,curr_user:int = Depends(oauth2.get_current_user)):
#    cursor.execute("""UPDATE posts SET title = %s , message = %s , published = %s WHERE id = %s  RETURNING *""", (post.title , post.message , post.published , str(id) ,))

#    updated_post = cursor.fetchone()
#    conn.commit()

   post_query = db.query(models.Post).filter(models.Post.id == id)
   post_update = post_query.first()

   if post_update == None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,  detail = f"post with id {id} doesn't exist")
   
   
   if post_update.owner_id != curr_user.id:
         raise HTTPException(status_code = status.HTTP_403_FORBIDDEN , detail = f"Invalid user")
   
   post_query.update(post.dict() , synchronize_session = False)
   db.commit()
    
   return post_query.first()   