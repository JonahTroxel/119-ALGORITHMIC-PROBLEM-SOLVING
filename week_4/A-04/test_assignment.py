"""Focused checks with independently expected answers."""

from copy import deepcopy
from main import linear_search, binary_search, sort_records
from ticket_data import TICKETS
from search_support import id_key, category_key


def assignment_checks():
    original = deepcopy(TICKETS)
    by_id = sort_records(TICKETS, id_key)
    assert TICKETS == original, "sort_records must not change its input"
    assert [t["id"] for t in by_id] == ["T401", "T402", "T403", "T404", "T405", "T406"]

    # Found, with view-relative positions
    assert linear_search(TICKETS, "T403")[0] == 0
    assert binary_search(by_id, "T403")[0] == 2
    for i, t in enumerate(by_id):                      # every ID, incl. first/last
        assert binary_search(by_id, t["id"])[0] == i
        assert by_id[binary_search(by_id, t["id"])[0]]["id"] == t["id"]
        assert TICKETS[linear_search(TICKETS, t["id"])[0]]["id"] == t["id"]

    # Absent: below, between, above
    for missing in ("T400", "T403.5", "T499"):
        assert linear_search(TICKETS, missing)[0] is None
        assert binary_search(by_id, missing)[0] is None

    # Traces include the matching visit and real values
    pos, trace = linear_search(TICKETS, "T403")
    assert trace == [(0, "T403")]
    pos, trace = binary_search(by_id, "T403")
    assert trace == [(0, 5, 2, "T403")]
    assert binary_search(by_id, "T499")[1] == [
        (0, 5, 2, "T403"), (3, 5, 4, "T405"), (5, 5, 5, "T406")]

    # Empty and singleton
    assert linear_search([], "T401") == (None, [])
    assert binary_search([], "T401") == (None, [])
    one = [TICKETS[1]]
    assert linear_search(one, "T401") == (0, [(0, "T401")])
    assert binary_search(one, "T401") == (0, [(0, 0, 0, "T401")])
    assert binary_search(one, "T402")[0] is None

    # Duplicates: accept any matching category
    by_cat = sort_records(TICKETS, category_key)
    for cat in ("account", "network", "software"):
        p = binary_search(by_cat, cat, key=category_key)[0]
        assert p is not None and by_cat[p]["category"] == cat
        p = linear_search(TICKETS, cat, key=category_key)[0]
        assert TICKETS[p]["category"] == cat
    assert binary_search(by_cat, "hardware", key=category_key)[0] is None

    # Input unchanged after all searches, including misses
    assert TICKETS == original

    # Deliberate invalid-order example (kept separate from valid tests)
    assert linear_search(TICKETS, "T401")[0] == 1
    assert binary_search(TICKETS, "T401")[0] is None


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run tests without -O so assertions are enabled.")
    assignment_checks()
    print("AL04 checks passed.")