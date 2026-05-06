from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, func, select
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

@router.post("/follow/{user_id}", response_model=FollowResponse, status_code=201)
def follow_user(user_id: str, db: Session = Depends(get_db)):
    # TODO: Implement
    ...

@router.delete("/follows/{user_id}", response_model=UnfollowResponse, status_code=200)
def unfollow_user(user_id: str, db: Session = Depends(get_db)):
    # TODO: Implement
    ...

@router.get("/{user_id}/followers", response_model=FollowersResponse, status_code=200)
def get_followers(user_id: str, db: Session = Depends(get_db)):
    # TODO: Implement
    ...

@router.get("/{user_id}/following", response_model=FollowingResponse, status_code=200)
def get_following(user_id: str, db: Session = Depends(get_db)):
    # TODO: Implement
    ...

@router.get("/{user_id}/stats", response_model=StatsResponse, status_code=200)
def get_stats(user_id: str, db: Session = Depends(get_db)):
    # TODO: Implement
    stmt = select(func.count()).where(Follow.follower_id == user_id)
    follows = db.scalar(stmt)
    stmt2 = select(func.count()).where(Follow.followee_id == user_id)
    followers = db.scalar(stmt2)

    return {"userId":user_id, "followingCount":follows, "followerCount":followers}
    ...