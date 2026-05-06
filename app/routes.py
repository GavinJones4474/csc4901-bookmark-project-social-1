from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .database import get_db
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
    ...