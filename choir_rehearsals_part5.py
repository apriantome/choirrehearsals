# === Stage 5: Связанная сущность ===
# Project: ChoirRehearsals
from datetime import date


class Rehearsal:
    """A rehearsal scheduled for a choir, tracked by unique id."""

    def __init__(self, rehearsal_id, date_of_rehearsal, location, participants):
        self.rehearsal_id = rehearsal_id
        self.date_of_rehearsal = date_of_rehearsal
        self.location = location
        self.participants = participants


def generate_rehearsal_id(existing_ids, prefix="R"):
    """Return a rehearsal id not present in existing_ids."""
    counter = 1
    candidate = f"{prefix}{counter:03d}"
    while candidate in existing_ids:
        counter += 1
        candidate = f"{prefix}{counter:03d}"
    return candidate


def add_rehearsal(rehearsals, ids_by_singer, rehearsal_id, date_of_rehearsal, location, participant_ids):
    """Add a rehearsal to the collection and register singer ids.

    Args:
        rehearsals: dict mapping rehearsal_id -> Rehearsal
        ids_by_singer: dict mapping singer_id -> Singer, updated in place
        rehearsal_id: unique identifier for the new rehearsal
        date_of_rehearsal: date the rehearsal takes place
        location: str, where the rehearsal takes place
        participant_ids: iterable of singer ids attending

    Returns:
        True if the rehearsal was added, otherwise False.
    """
    if rehearsal_id in rehearsals:
        return False

    participants = []
    for singer_id in participant_ids:
        singer = ids_by_singer.get(singer_id)
        if singer is not None:
            participants.append(singer)

    new_rehearsal = Rehearsal(
        rehearsal_id,
        date_of_rehearsal,
        location,
        participants,
    )
    rehearsals[rehearsal_id] = new_rehearsal
    return True


def get_rehearsal_by_id(rehearsals, rehearsal_id):
    """Return the rehearsal with the given id, or None if not found."""
    return rehearsals.get(rehearsal_id)


def list_participants(rehearsal):
    """Return the list of singers participating in the rehearsal."""
    return list(rehearsal.participants)


def rehearsal_count(rehearsals):
    """Return the number of rehearsals stored."""
    return len(rehearsals)
