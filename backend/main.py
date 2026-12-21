"""Profile API starter for SOUL motion.

Firebase Authentication is the identity provider. In production, verify the
Firebase ID token in this API before accepting or returning profile data.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="SOUL motion API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
)


class Profile(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    age: int = Field(ge=18, le=99)
    gender: str
    preference: str
    interests: list[str] = Field(max_length=20)
    height: int | None = Field(default=None, ge=80, le=250)
    weight: int | None = Field(default=None, ge=25, le=400)
    city: str = Field(default="", max_length=120)
    photos: list[str] = Field(min_length=2, max_length=5)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/profiles/validate")
def validate_profile(profile: Profile):
    """Validate an onboarding payload; persistence can be added with a datastore."""
    return {"valid": True, "profile": profile}
