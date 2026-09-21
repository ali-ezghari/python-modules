from datetime import datetime
from typing import Optional

try:
    from pydantic import BaseModel, Field, ValidationError
except ImportError:
    print("Install pydantic module")


class PydanticModel(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(le=100.0)
    oxygen_level: float = Field(le=100.0)
    last_maintenance: datetime = Field(default_factory=datetime.now)
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("========================================")
    try:
        instance: PydanticModel = PydanticModel(
            station_id="ISSOO1",
            name=" International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            # is_operational=True,
        )
        print("Valid station created:")
        print(f"ID: {instance.station_id}")
        print(f"Name: {instance.name}")
        print(f"Crew: {instance.crew_size} people")
        print(f"Power: {instance.power_level}%")
        print(f"Oxygen: {instance.oxygen_level}%")
        print(f"Status: {instance.is_operational}")

        # instance: PydanticModel = PydanticModel(
        #     station_id="ddd",
        #     name="fddd",
        #     crew_size=30,
        #     power_level=85.5,
        #     oxygen_level=92.3,
        #     is_operational=True,
        # )
    except ValidationError as e:
        print("Expected validation error")
        print(e)
    print("========================================")


if __name__ == "__main__":
    main()
