# === Stage 2: Проверка полей ===
# Project: ChoirRehearsals
import datetime


class ChoirDataError(ValueError):
    """Raised when choir entity input is invalid."""


def normalize_name(raw):
    name = raw.strip()
    if not name:
        raise ChoirDataError("Name cannot be empty.")
    parts = [p for p in name.split() if p]
    if len(parts) > 1:
        return parts[0].title() + " " + parts[-1].lower()
    return name.title()


def normalize_role(raw):
    role = raw.strip()
    if not role:
        raise ChoirDataError("Role cannot be empty.")
    role = role.strip(" .!").lower()
    if not role:
        raise ChoirDataError("Role cannot be empty.")
    return role


def normalize_phone(raw):
    phone = raw.strip()
    if not phone:
        raise ChoirDataError("Phone number cannot be empty.")
    digits = "".join(ch for ch in phone if ch.isdigit())
    if len(digits) < 7:
        raise ChoirDataError("Phone number must contain at least 7 digits.")
    if len(digits) > 11:
        raise ChoirDataError("Phone number is too long.")
    return "+{}{}".format(phone[0], digits[1:])


def parse_join_date(raw):
    date_str = raw.strip()
    if not date_str:
        raise ChoirDataError("Join date cannot be empty.")
    try:
        return datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise ChoirDataError("Join date must be in YYYY-MM-DD format.")


class Singer:
    def __init__(self, name, role, phone, join_date):
        self.name = name
        self.role = role
        self.phone = phone
        self.join_date = join_date

    def __repr__(self):
        return "Singer(name={!r}, role={!r}, phone={!r}, join_date={!r})".format(
            self.name, self.role, self.phone, self.join_date
        )


def build_singer(raw_name, raw_role, raw_phone, raw_join_date):
    try:
        singer = Singer(
            normalize_name(raw_name),
            normalize_role(raw_role),
            normalize_phone(raw_phone),
            parse_join_date(raw_join_date),
        )
    except ChoirDataError as err:
        raise err
    return singer


if __name__ == "__main__":
    sample = build_singer("ivan ivanov", "Soprano.", "+7 900 123-45-67", "2023-05-01")
    print(sample)
