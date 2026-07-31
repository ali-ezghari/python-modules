from datetime import datetime
from typing import Optional
from typing_extensions import Self
from enum import Enum
from typing import List

try:
    from pydantic import BaseModel, Field, ValidationError, model_validator
except ImportError:
    print("Install pydantic module")
    exit(1)


class Rank(Enum):
    CADET = 1
    OFFICER = 2
    LIEUTENANT = 3
    CAPTAIN = 4
    COMMANDER = 5


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=80)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime = Field(default_factory=datetime.now)

    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: Optional[str] = Field(default="planned")
    budget_millions: float = Field(ge=1, le=10000)

    @model_validator(mode="after")
    def checker(self) -> Self:
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        for member in self.crew:
            if not member.is_active:
                raise ValueError("All crew members must be activate")
        if any(
            member.rank not in (Rank.CAPTAIN, Rank.COMMANDER) for member in self.crew
        ):
            raise ValueError("Must be at least one captain level in the mission")
        if self.duration_days > 365:
            half: int = len(self.crew) // 2
            for member in self.crew[:half]:
                if member.years_experience < 5:
                    raise ValueError("Must meet expected experience years")
        return self
