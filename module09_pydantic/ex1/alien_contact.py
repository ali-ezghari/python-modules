from datetime import datetime
from typing import Optional
from typing_extensions import Self
from enum import Enum

try:
    from pydantic import BaseModel, Field, ValidationError, model_validator
except ImportError:
    print("Install pydantic module")
    exit(1)


class ContactType(Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlientContactModel(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime = Field(default_factory=datetime.now)
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(min_length=0, max_length=500, default=None)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def checker(self) -> Self:
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact id must start with 'AC'")
        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError("Physical contact must be verified")
        if self.contact_type == ContactType.telepathic and self.witness_count < 3:
            raise ValueError("Telepathic contact requires at least 3 witnesses")
        if self.signal_strength > 7.0 and self.message_received == None:
            raise ValueError("Strong signals should include received messages")
        return self


if __name__ == "__main__":
    try:
        obj: AlientContactModel = AlientContactModel(
            contact_id="AC_xkuz2",
            timestamp=datetime.now(),
            location="nepton",
            contact_type=ContactType.physical,
            signal_strength=8,
            duration_minutes=20,
            witness_count=3,
            message_received="Hellp something strange is coming toward us",
            is_verified=True,
        )
        print("Alien Contact Log Validation")
        print("======================================")
        print("Valid contact report")
        print(f"ID: {obj.contact_id}")
        print(f"Type: {obj.contact_type}")
        print(f"Location: {obj.location}")
        print(f"Signal: {obj.signal_strength}")
        print(f"Duration: {obj.duration_minutes}")
        print(f"Witnesses: {obj.witness_count}")
        print(f"Message: {obj.message_received}")
        print("======================================")
        obj: AlientContactModel = AlientContactModel(
            contact_id="AC_xkuz2",
            timestamp=datetime.now(),
            location="nepton",
            contact_type=ContactType.telepathic,
            signal_strength=8,
            duration_minutes=20,
            witness_count=2,
            message_received="Hellp something strange is coming toward us",
            is_verified=True,
        )
    except ValidationError as e:
        for err in e.errors():
            print(err["msg"].removeprefix("Value error, "))
