from sqlalchemy import Column, String, DateTime, Index
from sqlalchemy.sql import func
from .database import Base


class Follow(Base):
    __tablename__ = "follows"

    follower_id = Column(String, primary_key=True)
    followee_id = Column(String, primary_key=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )


# indexes for faster lookup
Index("idx_followee_id", Follow.followee_id)
Index("idx_follower_id", Follow.follower_id)