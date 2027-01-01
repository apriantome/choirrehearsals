# === Stage 3: Хранилище в памяти ===
# Project: ChoirRehearsals
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Singer:
    name: str
    part: str
    phone: str
    joined_on: date
    id: str = ""

    def __post_init__(self) -> None:
        if not self.id:
            self.id = self._generate_id()

    @staticmethod
    def _generate_id() -> str:
        return f"SNG-{Singer._counter:04d}"


Singer._counter = 0


class SingerStore:
    def __init__(self) -> None:
        self._singers: dict[str, Singer] = {}

    def add(self, singer: Singer) -> Singer:
        self._singers[singer.id] = singer
        return singer

    def get(self, singer_id: str) -> Singer | None:
        return self._singers.get(singer_id)

    def list_singers(self) -> list[Singer]:
        return list(self._singers.values())

    def count(self) -> int:
        return len(self._singers)


def create_demo_store() -> SingerStore:
    store = SingerStore()
    store.add(Singer("Alice", "Soprano", "+1234567890", date(2024, 1, 15)))
    store.add(Singer("Bob", "Alto", "+1234567891", date(2024, 2, 20)))
    store.add(Singer("Carol", "Tenor", "+1234567892", date(2024, 3, 10)))
    return store


if __name__ == "__main__":
    store = create_demo_store()
    for singer in store.list_singers():
        print(f"{singer.id}: {singer.name} ({singer.part}) {singer.phone}")
    print(f"Total singers: {store.count()}")
    found = store.get("SNG-0001")
    if found:
        print(f"Found: {found.name}")
    else:
        print("Not found")
