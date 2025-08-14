from typing import List, Optional
from fastapi import status, HTTPException, Response, Depends, APIRouter
from sqlalchemy.orm import Session
from sqlalchemy import func
from .. import models,schemas
from ..database import get_db
from . import oauth2

router = APIRouter(
    prefix = "/posts",
    tags= ["Posts"]
)

@router.get('/', response_model= List[schemas.PostOut])
def getPosts(
    db: Session = Depends(get_db),
    current_user : int = Depends(oauth2.get_current_user), limit: int = 10, skip: int = 0, search: Optional[str] = ""):
# Use of Regular SQL Method using now in SQL ALchemy    
#    cursor.execute("""SELECT * FROM posts""")
#    posts = cursor.fetchall()
#    posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()

    result = db.query(
        models.Post, 
        func.count(models.Vote.post_id).label('votes')).join(
            models.Vote, models.Vote.post_id == models.Post.id,
            isouter= True).group_by(models.Post.id).filter(
                models.Post.title.contains(search)).limit(limit).offset(skip).all()
    
    return [{"Post": post, "votes": votes} for post, votes in result]


@router.post('/', status_code= status.HTTP_201_CREATED, response_model= schemas.Post)
def createPost(post: schemas.PostCreate,
               db: Session = Depends(get_db),
               current_user : int = Depends(oauth2.get_current_user)): # post_new : Post
    # Use of Regular SQL Method using now in SQL ALchemy
    # cursor.execute("""INSERT INTO posts(title, content, published) VALUES (%s, %s, %s) RETURNING *""",(post_new.title, post_new.content, post_new.published))
    # new_post = cursor.fetchone()
    # conn.commit()

    print(current_user.id)
    new_post = models.Post(owner_id = current_user.id, **dict(post))
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post



@router.get("/{id}", response_model= schemas.PostOut)
def get_post(id: int, db: Session = Depends(get_db), current_user : int = Depends(oauth2.get_current_user)):
    # Use of Regular SQL Method using now in SQL ALchemy
    # cursor.execute("""SELECT * FROM posts WHERE ID = %s""", (str(id)))
    # post = cursor.fetchone()

    #post_query = db.query(models.Post).filter(models.Post.id == id)

    post_query = db.query(
        models.Post, 
        func.count(models.Vote.post_id).label('votes')).join(
            models.Vote, models.Vote.post_id == models.Post.id,
            isouter= True).group_by(models.Post.id).filter(models.Post.id == id)

    post,votes = post_query.first()

    if post.owner_id != current_user.id:
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail= "Access Unauthorized")
    if not post:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= f"post with id: {id} was not found")
    return {"Post": post, "votes": votes}

@router.delete("/{id}", status_code= status.HTTP_204_NO_CONTENT)
def delete_post(id :int, db: Session = Depends(get_db), current_user : int = Depends(oauth2.get_current_user)):
     # delete post implementation

    # Use of Regular SQL Method using now in SQL ALchemy
    # cursor.execute("""DELETE FROM posts WHERE ID = %s""", (str(id)))
    # conn.commit()

    post_query = db.query(models.Post).filter(models.Post.id == id)

    post = post_query.first()

    if post == None:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= f"Post with {id} does not exist")
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail= "Access Unauthorized")
    
    post_query.delete(synchronize_session= False)
    db.commit()
    return Response(status_code= status.HTTP_204_NO_CONTENT)

@router.put('/{id}', response_model= schemas.Post)
def update_post(id:int,updated_post : schemas.PostCreate, db: Session = Depends(get_db), current_user : int = Depends(oauth2.get_current_user)):

    # Use of Regular SQL Method using now in SQL ALchemy
    # cursor.execute("""UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING *""", (post.title, post.content, post.published, str(id)))
    # updated_post = cursor.fetchone()
    # conn.commit()

    post_query = db.query(models.Post).filter(models.Post.id == id)
    
    post = post_query.first()
    if post == None:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail= f"Post with {id} does not exist")
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code= status.HTTP_403_FORBIDDEN, detail= "Access Unauthorized")    
    
    post_query.update(dict(updated_post), synchronize_session= False)
    db.commit()
    
    return post_query.first()