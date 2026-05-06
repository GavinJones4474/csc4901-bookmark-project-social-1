from sqlalchemy import Column, String, DateTime, UniqueConstraint
from sqlalchemy.sql import func
from .database import Base

class Follow(Base):
    __tablename__ = "follows"

    follower_id = Column(String, nullable=False, primary_key=True)
    followee_id = Column(String, nullable=False, primary_key=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    __table_args__ = (
        UniqueConstraint('follower_id', 'followee_id', name='uq_follower_followee'),
    )
    