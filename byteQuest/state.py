
"""Application state for ByteQuest."""

import json
import os
import io
import contextlib
from datetime import datetime, timezone, timedelta
from typing import Optional

import reflex as rx
from sqlmodel import select

from byteQuest.models import (
    User,
    UserSession,
    Track,
    Quest,
    Lesson,
    UserQuestProgress,
    UserLessonProgress,
    Achievement,
    UserAchievement,
)

from byteQuest.auth import (
    hash_password,
    verify_password,
    generate_token,
    create_session,
    get_user_by_token,
    google_auth_url,
)

from byteQuest.data.tracks import TRACKS, TRACK_ORDER


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def level_for_xp(xp: int) -> int:
    return max(1, (xp or 0) // 250 + 1)


def xp_for_level(level: int) -> int:
    return (level - 1) * 250


def xp_progress_to_next(xp: int) -> tuple[int, int, int]:
    level = level_for_xp(xp)
    start = xp_for_level(level)
    end = xp_for_level(level + 1)

    current = (xp or 0) - start
    needed = end - start

    percent = int((current / needed) * 100) if needed else 100

    return current, needed, min(percent, 100)


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def today_str() -> str:
    return now_utc().date().isoformat()


def lesson_key(track: str, quest: str, lesson: str) -> str:
    return f"{track}-{quest}-{lesson}"


# ---------------------------------------------------------------------------
# Database seeding
# ---------------------------------------------------------------------------

def seed_database() -> None:
    """Create tables and seed tracks, quests, lessons, achievements if empty."""

    from reflex.model import get_engine
    from byteQuest.models import SQLModel

    engine = get_engine()
    SQLModel.metadata.create_all(engine)

    with rx.session() as session:

        existing = session.exec(select(Track)).first()

        if not existing:
            for slug in TRACK_ORDER:
                data = TRACKS[slug]

                session.add(
                    Track(
                        slug=slug,
                        title=data["title"],
                        description=data["description"],
                        difficulty=data["difficulty"],
                        estimated_time=data["estimated_time"],
                        xp_reward=data["xp_reward"],
                        icon=data["icon"],
                        accent=data["accent"],
                    )
                )

            session.commit()

        for slug in TRACK_ORDER:
            data = TRACKS[slug]

            track = session.exec(
                select(Track).where(Track.slug == slug)
            ).first()

            if not track:
                continue

            already = session.exec(
                select(Quest).where(Quest.track_id == track.id)
            ).first()

            if already:
                continue

            for qi, qdata in enumerate(data["quests"]):

                quest = Quest(
                    track_id=track.id,
                    slug=qdata["slug"],
                    title=qdata["title"],
                    description=qdata["description"],
                    xp=qdata["xp"],
                    difficulty=qdata["difficulty"],
                    icon=qdata["icon"],
                    order_index=qi,
                )

                session.add(quest)
                session.flush()

                for li, ldata in enumerate(qdata["lessons"]):

                    session.add(
                        Lesson(
                            quest_id=quest.id,
                            slug=ldata["slug"],
                            title=ldata["title"],
                            introduction=ldata["introduction"],
                            concepts=json.dumps(ldata["concepts"]),
                            code_examples=json.dumps(ldata["code_examples"]),
                            practical_examples=ldata["practical_examples"],
                            common_mistakes=json.dumps(
                                ldata["common_mistakes"]
                            ),
                            knowledge_check=json.dumps(
                                ldata["knowledge_check"]
                            ),
                            order_index=li,
                        )
                    )

            session.commit()

        existing_ach = session.exec(
            select(Achievement)
        ).first()

        if not existing_ach:

            achievements = [
                Achievement(
                    name="First Steps",
                    description="Complete your first quest.",
                    badge_icon="award",
                    xp_required=0,
                    quests_required=1,
                ),
                Achievement(
                    name="Rising Star",
                    description="Complete 5 quests.",
                    badge_icon="star",
                    xp_required=0,
                    quests_required=5,
                ),
                Achievement(
                    name="Dedicated Learner",
                    description="Complete 10 quests.",
                    badge_icon="zap",
                    xp_required=0,
                    quests_required=10,
                ),
                Achievement(
                    name="Level 5 Reached",
                    description="Reach level 5.",
                    badge_icon="trending-up",
                    xp_required=1000,
                    quests_required=0,
                ),
                Achievement(
                    name="On a Roll",
                    description="Maintain a 3-day streak.",
                    badge_icon="flame",
                    xp_required=0,
                    quests_required=0,
                ),
            ]

            for ach in achievements:
                session.add(ach)

            session.commit()


# ---------------------------------------------------------------------------
# Progress database helpers
# ---------------------------------------------------------------------------

def get_completed_quest_keys(session, user_id: int) -> set[str]:

    rows = session.exec(
        select(UserQuestProgress.quest_id)
        .where(
            UserQuestProgress.user_id == user_id,
            UserQuestProgress.completed == True,
        )
    ).all()

    if not rows:
        return set()

    quest_ids = list(rows)

    quests = session.exec(
        select(Quest.id, Quest.slug, Track.slug)
        .join(Track)
        .where(Quest.id.in_(quest_ids))
    ).all()

    return {
        f"{tslug}-{qslug}"
        for _qid, qslug, tslug in quests
    }


def get_completed_lesson_keys(session, user_id: int) -> set[str]:

    rows = session.exec(
        select(UserLessonProgress.lesson_id)
        .where(
            UserLessonProgress.user_id == user_id,
            UserLessonProgress.completed == True,
        )
    ).all()

    if not rows:
        return set()

    lesson_ids = list(rows)

    lessons = session.exec(
        select(
            Lesson.id,
            Lesson.slug,
            Quest.slug,
            Track.slug,
        )
        .join(Quest, Lesson.quest_id == Quest.id)
        .join(Track, Quest.track_id == Track.id)
        .where(Lesson.id.in_(lesson_ids))
    ).all()

    return {
        f"{tslug}-{qslug}-{lslug}"
        for _lid, lslug, qslug, tslug in lessons
    }


# ---------------------------------------------------------------------------
# Application State
# ---------------------------------------------------------------------------

class AppState(rx.State):

    # -----------------------------------------------------------------------
    # Authentication
    # -----------------------------------------------------------------------

    token: str = rx.LocalStorage(
        "",
        name="bytequest_token",
        sync=True,
    )

    is_authenticated: bool = False
    auth_loading: bool = False
    auth_error: str = ""
    auth_message: str = ""

    # -----------------------------------------------------------------------
    # User profile
    # -----------------------------------------------------------------------

    user_id: Optional[int] = None
    user_email: str = ""
    user_username: str = ""
    user_profile_image: str = ""
    user_bio: str = ""

    user_xp: int = 0
    user_level: int = 1
    user_streak: int = 0

    # -----------------------------------------------------------------------
    # Learning
    # -----------------------------------------------------------------------

    selected_track: str = "python"
    selected_quest: str = ""
    selected_lesson: str = ""

    loading: bool = False

    completed_quests: list[str] = []
    completed_lessons: list[str] = []

    # -----------------------------------------------------------------------
    # UI
    # -----------------------------------------------------------------------

    show_celebration: bool = False
    celebration_xp: int = 0

    knowledge_correct: bool = False
    knowledge_feedback: str = ""
    knowledge_answered: bool = False
    knowledge_selected: int = 0

    # -----------------------------------------------------------------------
    # Code editor
    # -----------------------------------------------------------------------

    code_editor: str = ""
    code_output: str = ""
    code_running: bool = False
    code_passed: bool = False

    # -----------------------------------------------------------------------
    # Authentication
    # -----------------------------------------------------------------------

    @rx.event
    def check_auth(self):

        self.auth_loading = True

        try:
            with rx.session() as session:
                user = get_user_by_token(session, self.token)

            if user:

                self._set_user(user)
                self.is_authenticated = True

                if self.router.page.full_path in [
                    "/login",
                    "/register",
                ]:
                    return rx.redirect("/dashboard")

            else:

                self._clear_user()

                if self.router.page.full_path in [
                    "/dashboard",
                    "/account",
                ]:
                    return rx.redirect("/login")

        finally:
            self.auth_loading = False

    def _set_user(self, user: User):

        self.user_id = user.id
        self.user_email = user.email or ""
        self.user_username = user.username or ""
        self.user_profile_image = user.profile_image or ""
        self.user_bio = user.bio or ""

        self.user_xp = user.xp or 0
        self.user_level = user.level or 1
        self.user_streak = user.streak or 0

        self.is_authenticated = True

        self._load_progress()

    def _clear_user(self):

        self.user_id = None

        self.user_email = ""
        self.user_username = ""
        self.user_profile_image = ""
        self.user_bio = ""

        self.user_xp = 0
        self.user_level = 1
        self.user_streak = 0

        self.is_authenticated = False

        self.completed_quests = []
        self.completed_lessons = []

    def _load_progress(self):

        if not self.user_id:
            return

        with rx.session() as session:

            self.completed_quests = list(
                get_completed_quest_keys(
                    session,
                    self.user_id,
                )
            )

            self.completed_lessons = list(
                get_completed_lesson_keys(
                    session,
                    self.user_id,
                )
            )

    # -----------------------------------------------------------------------
    # Registration
    # -----------------------------------------------------------------------

    @rx.event
    def register(self, form_data: dict):

        self.auth_loading = True
        self.auth_error = ""
        self.auth_message = ""

        try:

            email = (
                form_data.get("email") or ""
            ).strip().lower()

            username = (
                form_data.get("username") or ""
            ).strip()

            password = form_data.get("password") or ""

            if not email or not username or not password:
                self.auth_error = "Please fill in all fields."
                return

            with rx.session() as session:

                if session.exec(
                    select(User).where(User.email == email)
                ).first():

                    self.auth_error = (
                        "An account with this email already exists."
                    )
                    return

                if session.exec(
                    select(User).where(User.username == username)
                ).first():

                    self.auth_error = "Username already taken."
                    return

                user = User(
                    email=email,
                    username=username,
                    password_hash=hash_password(password),
                )

                session.add(user)
                session.commit()
                session.refresh(user)

                db_session = create_session(user, session)

            self.token = db_session.token

            self._set_user(user)

            self.auth_message = "Account created successfully!"

        except Exception as exc:
            self.auth_error = f"Registration failed: {exc}"

        finally:
            self.auth_loading = False

    # -----------------------------------------------------------------------
    # Login
    # -----------------------------------------------------------------------

    @rx.event
    def login(self, form_data: dict):

        self.auth_loading = True
        self.auth_error = ""
        self.auth_message = ""

        try:

            email = (
                form_data.get("email") or ""
            ).strip().lower()

            password = form_data.get("password") or ""

            with rx.session() as session:

                user = session.exec(
                    select(User).where(User.email == email)
                ).first()

                if not user or not user.password_hash:
                    self.auth_error = "Invalid email or password."
                    return

                if not verify_password(
                    password,
                    user.password_hash,
                ):
                    self.auth_error = "Invalid email or password."
                    return

                db_session = create_session(user, session)

            self.token = db_session.token

            self._set_user(user)

            self.auth_message = "Welcome back!"

            return rx.redirect("/dashboard")

        except Exception as exc:
            self.auth_error = f"Login failed: {exc}"

        finally:
            self.auth_loading = False

    # -----------------------------------------------------------------------
    # Google OAuth
    # -----------------------------------------------------------------------

    @rx.event
    def google_login(self):

        url = google_auth_url()

        if not url:
            self.auth_error = (
                "Google OAuth is not configured. "
                "Set GOOGLE_CLIENT_ID."
            )
            return

        return rx.redirect(url)

    @rx.event
    def google_callback(self):

        query = self.router.url.query_parameters

        error = query.get("error", "")
        code = query.get("code", "")

        if error:
            self.auth_error = (
                f"Google sign-in failed: {error}"
            )
            return rx.redirect("/login")

        if not code:
            self.auth_error = (
                "No authorization code received."
            )
            return rx.redirect("/login")

        self.auth_loading = True

        try:

            import urllib.request
            import urllib.parse

            client_id = os.getenv(
                "GOOGLE_CLIENT_ID",
                "",
            )

            client_secret = os.getenv(
                "GOOGLE_CLIENT_SECRET",
                "",
            )

            redirect_uri = os.getenv(
                "GOOGLE_REDIRECT_URI",
                "http://localhost:3000/auth/google/callback",
            )

            if not client_id or not client_secret:
                self.auth_error = (
                    "Google OAuth is not fully configured."
                )
                return rx.redirect("/login")

            token_data = urllib.parse.urlencode({
                "client_id": client_id,
                "client_secret": client_secret,
                "code": code,
                "grant_type": "authorization_code",
                "redirect_uri": redirect_uri,
            }).encode()

            req = urllib.request.Request(
                "https://oauth2.googleapis.com/token",
                data=token_data,
                headers={
                    "Content-Type": (
                        "application/x-www-form-urlencoded"
                    )
                },
            )

            with urllib.request.urlopen(
                req,
                timeout=15,
            ) as resp:

                tokens = json.loads(
                    resp.read().decode()
                )

            access_token = tokens.get(
                "access_token",
                "",
            )

            if not access_token:
                raise ValueError(
                    "Google did not return an access token."
                )

            user_req = urllib.request.Request(
                "https://www.googleapis.com/oauth2/v2/userinfo",
                headers={
                    "Authorization": (
                        f"Bearer {access_token}"
                    )
                },
            )

            with urllib.request.urlopen(
                user_req,
                timeout=15,
            ) as resp:

                profile = json.loads(
                    resp.read().decode()
                )

            google_id = str(
                profile.get("id", "")
            )

            email = (
                profile.get("email") or ""
            ).lower()

            username = (
                email.split("@")[0]
                if email
                else "user"
            )

            picture = profile.get(
                "picture",
                "",
            )

            if not google_id or not email:
                raise ValueError(
                    "Google did not return a valid user profile."
                )

            with rx.session() as session:

                user = session.exec(
                    select(User).where(
                        User.google_id == google_id
                    )
                ).first()

                if not user:

                    user = session.exec(
                        select(User).where(
                            User.email == email
                        )
                    ).first()

                if user:

                    user.google_id = google_id
                    user.profile_image = picture

                else:

                    base = username
                    counter = 1

                    while session.exec(
                        select(User).where(
                            User.username == username
                        )
                    ).first():

                        username = f"{base}{counter}"
                        counter += 1

                    user = User(
                        email=email,
                        username=username,
                        google_id=google_id,
                        profile_image=picture,
                    )

                    session.add(user)

                session.commit()
                session.refresh(user)

                db_session = create_session(
                    user,
                    session,
                )

            self.token = db_session.token

            self._set_user(user)

            self.auth_message = "Signed in with Google!"

            return rx.redirect("/dashboard")

        except Exception as exc:

            self.auth_error = (
                f"Google sign-in failed: {exc}"
            )

            return rx.redirect("/login")

        finally:
            self.auth_loading = False

    # -----------------------------------------------------------------------
    # Logout
    # -----------------------------------------------------------------------

    @rx.event
    def logout(self):

        with rx.session() as session:

            row = session.exec(
                select(UserSession).where(
                    UserSession.token == self.token
                )
            ).first()

            if row:
                session.delete(row)
                session.commit()

        self.token = ""

        self._clear_user()

        return rx.redirect("/")

    # -----------------------------------------------------------------------
    # Progress helpers
    # -----------------------------------------------------------------------

    def _update_streak(self):

        if not self.user_id:
            return

        now = now_utc()
        today_iso = today_str()

        with rx.session() as session:

            user = session.get(
                User,
                self.user_id,
            )

            if not user:
                return

            last = user.last_active

            last_iso = (
                last.date().isoformat()
                if last
                else ""
            )

            streak = user.streak or 0

            if last_iso == today_iso:
                pass

            elif (
                last_iso
                and datetime.fromisoformat(last_iso).date()
                == (now - timedelta(days=1)).date()
            ):
                streak += 1

            else:
                streak = 1

            user.streak = streak
            user.last_active = now

            session.add(user)
            session.commit()

            self.user_streak = streak

    def _award_xp(
        self,
        xp: int,
        source: str = "",
    ):

        if not self.user_id or not xp or xp <= 0:
            return

        with rx.session() as session:

            user = session.get(
                User,
                self.user_id,
            )

            if not user:
                return

            user.xp = (user.xp or 0) + xp
            user.level = level_for_xp(user.xp)

            session.add(user)
            session.commit()
            session.refresh(user)

            self.user_xp = user.xp
            self.user_level = user.level

        self._update_streak()
        self._check_achievements()

        self.show_celebration = True
        self.celebration_xp = xp

    def _check_achievements(self):

        if not self.user_id:
            return

        with rx.session() as session:

            user = session.get(
                User,
                self.user_id,
            )

            completed_count = len(
                [
                    q for q in self.completed_quests
                    if not q.startswith("track_complete-")
                ]
            )

            earned = session.exec(
                select(UserAchievement.achievement_id)
                .where(
                    UserAchievement.user_id == self.user_id
                )
            ).all()

            # Single-column queries return scalar IDs.
            earned_ids = set(earned)

            achievements = session.exec(
                select(Achievement)
            ).all()

            for ach in achievements:

                if ach.id in earned_ids:
                    continue

                unlocked = False

                if (
                    ach.xp_required
                    and user
                    and (user.xp or 0) >= ach.xp_required
                ):
                    unlocked = True

                elif (
                    ach.quests_required
                    and completed_count >= ach.quests_required
                ):
                    unlocked = True

                if unlocked:

                    session.add(
                        UserAchievement(
                            user_id=self.user_id,
                            achievement_id=ach.id,
                        )
                    )

            session.commit()

    # -----------------------------------------------------------------------
    # Learning
    # -----------------------------------------------------------------------

    @rx.event
    def set_track(self, track: str):

        if track in TRACKS:
            self.selected_track = track

    @rx.event
    def check_knowledge(
        self,
        correct_index: int,
        selected_index: int,
    ):

        self.knowledge_answered = True
        self.knowledge_selected = selected_index

        self.knowledge_correct = (
            selected_index == correct_index
        )

        if selected_index == correct_index:

            self.knowledge_feedback = (
                "Correct! Well done."
            )

        else:

            self.knowledge_feedback = (
                "Not quite right. Review the lesson and try again."
            )

    def reset_knowledge(self):

        self.knowledge_answered = False
        self.knowledge_selected = 0
        self.knowledge_correct = False
        self.knowledge_feedback = ""

    @rx.event
    def select_quest(
        self,
        track: str,
        quest: str,
    ):

        self.selected_track = track
        self.selected_quest = quest
        self.selected_lesson = ""

    @rx.event
    def select_lesson(
        self,
        track: str,
        quest: str,
        lesson: str,
    ):

        self.selected_track = track
        self.selected_quest = quest
        self.selected_lesson = lesson

        self.reset_knowledge()

    @rx.var
    def track_data(self) -> dict:
        return TRACKS.get(
            self.selected_track,
            {},
        )

    @rx.var
    def quests_for_track(self) -> list[dict]:
        return self.track_data.get(
            "quests",
            [],
        )

    @rx.var
    def is_quest_completed(self) -> bool:

        if not self.selected_quest or not self.selected_track:
            return False

        return (
            f"{self.selected_track}-{self.selected_quest}"
            in self.completed_quests
        )

    @rx.var
    def is_lesson_completed(self) -> bool:

        if not self.selected_lesson:
            return False

        key = lesson_key(
            self.selected_track,
            self.selected_quest,
            self.selected_lesson,
        )

        return key in self.completed_lessons

    # -----------------------------------------------------------------------
    # Lesson / quest completion
    # -----------------------------------------------------------------------

    @rx.event
    def complete_lesson(
        self,
        track: str,
        quest: str,
        lesson: str,
        xp: int,
    ):

        key = lesson_key(
            track,
            quest,
            lesson,
        )

        if key in self.completed_lessons:
            return

        self.completed_lessons.append(key)

        self._award_xp(
            xp,
            "lesson",
        )

        with rx.session() as session:

            user = (
                session.get(User, self.user_id)
                if self.user_id
                else None
            )

            if not user:
                return

            lesson_row = session.exec(
                select(Lesson)
                .join(
                    Quest,
                    Lesson.quest_id == Quest.id,
                )
                .join(
                    Track,
                    Quest.track_id == Track.id,
                )
                .where(
                    Track.slug == track,
                    Quest.slug == quest,
                    Lesson.slug == lesson,
                )
            ).first()

            if lesson_row:

                exists = session.exec(
                    select(UserLessonProgress).where(
                        UserLessonProgress.user_id == self.user_id,
                        UserLessonProgress.lesson_id == lesson_row.id,
                    )
                ).first()

                if not exists:

                    session.add(
                        UserLessonProgress(
                            user_id=self.user_id,
                            lesson_id=lesson_row.id,
                            completed=True,
                            xp_earned=xp,
                        )
                    )

                    session.commit()

        self._maybe_complete_quest(
            track,
            quest,
        )

    def _maybe_complete_quest(
        self,
        track: str,
        quest: str,
    ):

        qdata = next(
            (
                q for q in self.quests_for_track
                if q["slug"] == quest
            ),
            None,
        )

        if not qdata:
            return

        lessons = qdata.get(
            "lessons",
            [],
        )

        if not lessons:
            return

        done = all(
            lesson_key(
                track,
                quest,
                lesson["slug"],
            ) in self.completed_lessons
            for lesson in lessons
        )

        quest_key = f"{track}-{quest}"

        if (
            done
            and quest_key not in self.completed_quests
        ):

            self.completed_quests.append(quest_key)

            qxp = qdata.get(
                "xp",
                0,
            )

            self._award_xp(
                qxp,
                "quest",
            )

            with rx.session() as session:

                user = (
                    session.get(User, self.user_id)
                    if self.user_id
                    else None
                )

                if not user:
                    return

                quest_row = session.exec(
                    select(Quest)
                    .join(
                        Track,
                        Quest.track_id == Track.id,
                    )
                    .where(
                        Track.slug == track,
                        Quest.slug == quest,
                    )
                ).first()

                if quest_row:

                    exists = session.exec(
                        select(UserQuestProgress).where(
                            UserQuestProgress.user_id == self.user_id,
                            UserQuestProgress.quest_id == quest_row.id,
                        )
                    ).first()

                    if not exists:

                        session.add(
                            UserQuestProgress(
                                user_id=self.user_id,
                                quest_id=quest_row.id,
                                completed=True,
                                xp_earned=qxp,
                            )
                        )

                        session.commit()

            self._check_achievements()
            self._check_track_complete(track)

    def _check_track_complete(self, track: str):

        track_data = TRACKS.get(track)

        if not track_data:
            return

        quest_slugs = [
            q["slug"]
            for q in track_data.get("quests", [])
        ]

        if not quest_slugs:
            return

        done_all = all(
            f"{track}-{slug}" in self.completed_quests
            for slug in quest_slugs
        )

        track_key = f"track_complete-{track}"

        if (
            done_all
            and track_key not in self.completed_quests
        ):

            self.completed_quests.append(track_key)

            self._award_xp(
                500,
                "track_bonus",
            )

    # -----------------------------------------------------------------------
    # Code editor
    # -----------------------------------------------------------------------

    @rx.event
    def update_code_editor(self, code: str):

        self.code_editor = code
        self.code_passed = False
        self.code_output = ""

    @rx.event
    def run_code(self):

        code = self.code_editor or ""

        self.code_running = True
        self.code_output = "Running your code...\n"

        try:

            buf = io.StringIO()

            safe_builtins = {
                "print": lambda *args, **kwargs: print(
                    *args,
                    file=buf,
                    **kwargs,
                ),
                "len": len,
                "range": range,
                "str": str,
                "int": int,
                "float": float,
                "list": list,
                "dict": dict,
                "set": set,
                "sum": sum,
                "max": max,
                "min": min,
                "bool": bool,
                "tuple": tuple,
                "abs": abs,
                "round": round,
                "enumerate": enumerate,
                "zip": zip,
            }

            exec(
                code,
                {"__builtins__": safe_builtins},
                {},
            )

            self.code_output = (
                buf.getvalue()
                or "Code ran successfully (no output)."
            )

        except Exception as exc:

            self.code_output = f"Error: {exc}"

        finally:
            self.code_running = False

    # -----------------------------------------------------------------------
    # Computed values
    # -----------------------------------------------------------------------

    @rx.var
    def progress_percent(self) -> int:

        total = sum(
            len(track["quests"])
            for track in TRACKS.values()
        )

        if not total:
            return 0

        completed = len(
            [
                q for q in self.completed_quests
                if not q.startswith("track_complete-")
            ]
        )

        return min(
            100,
            int((completed / total) * 100),
        )

    @rx.var
    def xp_to_next(self) -> int:

        _, needed, _ = xp_progress_to_next(
            self.user_xp
        )

        return needed

    @rx.var
    def xp_in_level(self) -> int:

        current, _, _ = xp_progress_to_next(
            self.user_xp
        )

        return current

    # -----------------------------------------------------------------------
    # URL route parameters
    # -----------------------------------------------------------------------

    @rx.var
    def url_track_slug(self) -> str:

        return self.router.page.params.get(
            "track_slug",
            "",
        )

    @rx.var
    def url_quest_slug(self) -> str:

        return self.router.page.params.get(
            "quest_slug",
            "",
        )

    @rx.var
    def url_lesson_slug(self) -> str:

        return self.router.page.params.get(
            "lesson_slug",
            "",
        )
