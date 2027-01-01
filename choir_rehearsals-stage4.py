# === Stage 4: Редактирование записей ===
# Project: ChoirRehearsals
from datetime import date

VALID_PEARSON_FIELDS = ("name", "part", "phone", "joined_on")
PHONE_PATTERN = r"^\+?[0-9 ()-]{5,20}$"


class ChoirPerson:
    def __init__(self, person_id, name, part, phone, joined_on):
        self.person_id = person_id
        self.name = name
        self.part = part
        self.phone = phone
        self.joined_on = joined_on

    def to_dict(self):
        return {
            "person_id": self.person_id,
            "name": self.name,
            "part": self.part,
            "phone": self.phone,
            "joined_on": self.joined_on,
        }


def validate_phone(phone):
    return isinstance(phone, str) and __import__("re").fullmatch(PHONE_PATTERN, phone) is not None


def validate_changes(changes):
    if not isinstance(changes, dict):
        raise ValueError("changes must be a dictionary")
    for key in changes:
        if key not in VALID_PEARSON_FIELDS:
            raise ValueError(f"field '{key}' is not allowed for editing")
    if "name" in changes and not isinstance(changes["name"], str) or changes["name"].strip() == "":
        raise ValueError("'name' must be a non-empty string")
    if "part" in changes and not isinstance(changes["part"], str) or changes["part"].strip() == "":
        raise ValueError("'part' must be a non-empty string")
    if "phone" in changes and not validate_phone(changes["phone"]):
        raise ValueError("'phone' must be a valid phone number")
    if "joined_on" in changes and not isinstance(changes["joined_on"], date):
        raise ValueError("'joined_on' must be a date object")


def edit_person(person, changes):
    validate_changes(changes)
    person.name = changes["name"]
    person.part = changes["part"]
    person.phone = changes["phone"]
    person.joined_on = changes["joined_on"]
    return person.to_dict()
