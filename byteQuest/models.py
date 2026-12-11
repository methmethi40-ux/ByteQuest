"""Database models for ByteQuest."""

from datetime import datetime, timezone
from typing import Optional, List

from sqlmodel import SQLModel, Field, Relationship


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, unique=True)
    username: str = Field(index=True, unique=True)
    password_hash: Optional[str] = None
    google_id: Optional[str] = Field(default=None, index=True, unique=True)
    profile_image: Optional[str] = None
    bio: Optional[str] = None
    xp: int = Field(default=0)
    level: int = Field(default=1)
    streak: int = Field(default=0)
    last_active: Optional[datetime] = Field(default_factory=now_utc)
    created_at: datetime = Field(default_factory=now_utc)
    is_active: bool = Field(default=True)

    quest_progress: List["UserQuestProgress"] = Relationship(back_populates="user")
    lesson_progress: List["UserLessonProgress"] = Relationship(back_populates="user")
    achievements: List["UserAchievement"] = Relationship(back_populates="user")
    sessions: List["UserSession"] = Relationship(back_populates="user")


class UserSession(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    token: str = Field(index=True, unique=True)
    expires_at: datetime = Field(default_factory=now_utc)
    created_at: datetime = Field(default_factory=now_utc)

    user: Optional[User] = Relationship(back_populates="sessions")


class Track(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    slug: str = Field(index=True, unique=True)
    title: str
    description: str
    difficulty: str = "Beginner"
    estimated_time: str = "4-6 weeks"
    xp_reward: int = 0
    icon: str = "code"
    accent: str = "#a78bfa"
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=now_utc)

    quests: List["Quest"] = Relationship(back_populates="track")


class Quest(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    track_id: int = Field(foreign_key="track.id")
    slug: str = Field(index=True)
    title: str
    description: str
    xp: int = 0
    difficulty: str = "Beginner"
    icon: str = "code"
    order_index: int = Field(default=0)

    track: Optional[Track] = Relationship(back_populates="quests")
    lessons: List["Lesson"] = Relationship(back_populates="quest")
    user_progress: List["UserQuestProgress"] = Relationship(back_populates="quest")


class Lesson(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    quest_id: int = Field(foreign_key="quest.id")
    slug: str = Field(index=True)
    title: str
    introduction: str
    concepts: str = ""  # JSON stored as text
    code_examples: str = ""  # JSON stored as text
    practical_examples: str = ""
    common_mistakes: str = ""  # JSON stored as text
    knowledge_check: str = ""  # JSON stored as text
    order_index: int = Field(default=0)

    quest: Optional[Quest] = Relationship(back_populates="lessons")
    user_progress: List["UserLessonProgress"] = Relationship(back_populates="lesson")


class UserQuestProgress(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    quest_id: int = Field(foreign_key="quest.id")
    completed: bool = Field(default=False)
    completed_at: Optional[datetime] = Field(default_factory=now_utc)
    xp_earned: int = Field(default=0)

    user: Optional[User] = Relationship(back_populates="quest_progress")
    quest: Optional[Quest] = Relationship(back_populates="user_progress")


class UserLessonProgress(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    lesson_id: int = Field(foreign_key="lesson.id")
    completed: bool = Field(default=False)
    completed_at: Optional[datetime] = Field(default_factory=now_utc)
    xp_earned: int = Field(default=0)

    user: Optional[User] = Relationship(back_populates="lesson_progress")
    lesson: Optional[Lesson] = Relationship(back_populates="user_progress")


class Achievement(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: str
    badge_icon: str = "award"
    xp_required: int = 0
    quests_required: int = 0

    user_achievements: List["UserAchievement"] = Relationship(back_populates="achievement")


class UserAchievement(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    achievement_id: int = Field(foreign_key="achievement.id")
    earned_at: datetime = Field(default_factory=now_utc)

    user: Optional[User] = Relationship(back_populates="achievements")
    achievement: Optional[Achievement] = Relationship(back_populates="user_achievements")
