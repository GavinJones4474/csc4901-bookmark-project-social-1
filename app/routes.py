from urllib import response

from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy import func, select
from sqlalchemy.orm import Session
import requests
from .database import get_db
from .db_models import Follow
from .models import (
    FollowResponse,
    UnfollowResponse,
    FollowersResponse,
    FollowingResponse,
    StatsResponse,
)

router = APIRouter(prefix="/social")

USER_ADDRESS = "http://localhost:8000"

# get current user from User service
def get_current_user(authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing token")

    response = requests.get(
        f"{USER_ADDRESS}/users/me",
        headers={"Authorization": authorization}
    )

    if response.status_code != 200:
        raise HTTPException(status_code=401, detail="Invalid token")

    return response.json()


@router.post("/follows/{user_id}", response_model=FollowResponse, status_code=201)
def follow_user(
    user_id: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    follower_id = current_user["id"]

    if user_id == follower_id:
        raise HTTPException(status_code=400, detail="Cannot follow yourself")

    stmt = select(Follow).where(
        Follow.follower_id == follower_id,
        Follow.followee_id == user_id
    )

    existing = db.execute(stmt).scalar_one_or_none()

    if existing:
        raise HTTPException(status_code=409, detail="Already following user")

    follow = Follow(
        follower_id=follower_id,
        followee_id=user_id
    )

    db.add(follow)
    db.commit()
    db.refresh(follow)

    return {
    "follower_id": follower_id,
    "followee_id": user_id,
    "created_at": follow.created_at
    }


@router.delete("/follows/{user_id}", response_model=UnfollowResponse)
def unfollow_user(
    user_id: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    follower_id = current_user["id"]

    stmt = select(Follow).where(
        Follow.follower_id == follower_id,
        Follow.followee_id == user_id
    )

    follow = db.execute(stmt).scalar_one_or_none()

    if not follow:
        raise HTTPException(status_code=404, detail="Follow relationship not found")

    db.delete(follow)
    db.commit()

    return {
        "message": "Unfollowed successfully"
    }

@router.get("/{user_id}/followers", response_model=FollowersResponse, status_code=200)
def get_followers(user_id: str, db: Session = Depends(get_db)):
    stmt = select(Follow.follower_id).where(Follow.followee_id == user_id)
    followed = db.execute(stmt).scalars().all()
    stmt2 = select(func.count()).where(Follow.followee_id == user_id)
    followed_count = db.scalar(stmt2)
    
    followed_set = set(followed)
    
    #TODO figure out users address
    response = requests.get(f"{USER_ADDRESS}/users")
    usernames = response.json()
    
    #assuming usernames is [{user_Id:str, "Name":str}]
    out = list(filter(lambda x: x["id"] in followed_set, usernames))
    return {"user_id":user_id, "total":followed_count, "followers":out}



@router.get("/{user_id}/following", response_model=FollowingResponse, status_code=200)
def get_following(user_id: str, db: Session = Depends(get_db)):
    stmt = select(Follow.followee_id).where(Follow.follower_id == user_id)
    following = db.execute(stmt).scalars().all()
    stmt2 = select(func.count()).where(Follow.follower_id == user_id)
    following_count = db.scalar(stmt2)

    following_set = set(following)

    #TODO figure out users address
    response = requests.get(f"{USER_ADDRESS}/users")
    usernames = response.json()
    
    #assuming usernames is [{user_Id:str, "Name":str}]
    out = list(filter(lambda x: x["id"] in following_set, usernames))
    return {"user_id":user_id, "total":following_count, "following":out}


    


@router.get("/{user_id}/stats", response_model=StatsResponse, status_code=200)
def get_stats(user_id: str, db: Session = Depends(get_db)):
    # TODO: Implement
    stmt = select(func.count()).where(Follow.follower_id == user_id)
    follows = db.scalar(stmt)
    stmt2 = select(func.count()).where(Follow.followee_id == user_id)
    followers = db.scalar(stmt2)

    return {"user_Id":user_id, "followingCount":follows, "followerCount":followers}
    ...