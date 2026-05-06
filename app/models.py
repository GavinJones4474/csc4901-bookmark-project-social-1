from pydantic import BaseModel
from datetime import datetime

# POST /social/follow/{userId}
class FollowResponse(BaseModel):
    follower_id: str
    followee_id: str
    created_at: datetime

# DELETE /social/follows/{userId}
class UnfollowResponse(BaseModel):
    follower_id: str
    followee_id: str
    created_at: datetime

# GET /social{userId}/followers
class FollowUser(BaseModel):
    user_id: str
    name: str

class FollowersResponse(BaseModel):
    user_id: str
    total: int
    followers: list[FollowUser]

# GET /social/{userId}/following
class FollowingResponse(BaseModel):
    user_id: str
    total: int
    following: list[FollowUser]

# GET /social/{userId}/stats
class StatsResponse(BaseModel):
    user_id: str
    followers_count: int
    following_count: int

# Shared error response
class ErrorResponse(BaseModel):
    detail: str