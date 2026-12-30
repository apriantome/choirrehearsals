# === Stage 1: Каркас модуля ===
# Project: ChoirRehearsals
from dataclasses import dataclass
from datetime import date


@dataclass
class Singer:
    name: str
    part: str
    phone: str
    join_date: date


def make_demo_singers() -> list[Singer]:
    return [
        Singer(name="Anna", part="Soprano", phone="+1-555-0101", join_date=date(2021, 3, 12)),
        Singer(name="Maria", part="Soprano", phone="+1-555-0102", join_date=date(2019, 7, 4)),
        Singer(name="Ivan", part="Tenor", phone="+1-555-0103", join_date=date(2022, 1, 20)),
        Singer(name="Dmitri", part="Bass", phone="+1-555-0104", join_date=date(2018, 9, 30)),
    ]


def main() -> None:
    singers = make_demo_singers()
    print("ChoirRehearsals")
    print(f"Total singers: {len(singers)}")
    for singer in singers:
        print(f"{singer.name} ({singer.part}) {singer.phone} since {singer.join_date}")


if __name__ == "__main__":
    main()
