"""Checks for stable sorting, pipeline contracts, and the rule change."""

from copy import deepcopy
from itertools import permutations
from main import insertion_sort, build_views
from ticket_data import TICKETS
from search_support import id_key, days_key
from search_algorithms import linear_search, binary_search


def ids(records):
    return [r["id"] for r in records]


def assignment_checks():
    source = deepcopy(TICKETS)

    # Sort: empty, singleton
    assert insertion_sort([], days_key) == ([], 0, 0, [])
    one = [TICKETS[0]]
    ordered, comps, moves, trace = insertion_sort(one, days_key)
    assert ordered == one and ordered is not one and (comps, moves) == (0, 0)

    # Sort: counts and trace on the T4 fixture
    sel = [TICKETS[0], TICKETS[2], TICKETS[3], TICKETS[5]]   # T403 T405 T402 T406
    ordered, comps, moves, trace = insertion_sort(sel, days_key)
    assert ids(ordered) == ["T406", "T402", "T403", "T405"]  # T403 before T405: stable
    assert (comps, moves) == (6, 5)
    assert trace == [["T403", "T405", "T402", "T406"],
                    ["T402", "T403", "T405", "T406"],
                    ["T406", "T402", "T403", "T405"]]
    assert ids(sel) == ["T403", "T405", "T402", "T406"]      # input unchanged

    # Sort: parity with sorted() on every ordering (ties included),
    # new outer list, shared records
    for perm in permutations(TICKETS):
        recs = list(perm)
        ordered = insertion_sort(recs, days_key)[0]
        expected = sorted(recs, key=days_key)
        assert ordered == expected
        assert all(a is b for a, b in zip(ordered, expected))
        assert ordered is not recs
    rev = list(reversed(sel))                                # T406 T402 T405 T403
    assert ids(insertion_sort(rev, days_key)[0]) == ["T406", "T402", "T405", "T403"]

    # Views at thresholds
    expected_views = {
        4: (["T403", "T405", "T402", "T406"], ["T406", "T402", "T403", "T405"],
            ["T402", "T403", "T405", "T406"]),
        7: (["T403", "T405"], ["T403", "T405"], ["T403", "T405"]),
        8: ([], [], []),
        5: (["T403", "T405", "T402"], ["T402", "T403", "T405"], ["T402", "T403", "T405"]),
        0: (["T403", "T401", "T405", "T402", "T406"],) * 1 + (None, None),
    }
    for days, (sel_ids, disp_ids, search_ids) in expected_views.items():
        selected, display, search = build_views(TICKETS, days)
        assert ids(selected) == sel_ids
        if disp_ids is not None:
            assert ids(display) == disp_ids and ids(search) == search_ids
        assert "T404" not in ids(selected)                   # completed excluded
    assert build_views([], 4) == ([], [], [])

    # Shared record identity
    selected, display, search = build_views(TICKETS, 4)
    for view in (selected, display, search):
        assert all(any(r is t for t in TICKETS) for r in view)
    assert selected[0] is search[1]

    # Lookups, positions relative to the list searched
    assert linear_search(selected, "T403")[0] == 0
    assert binary_search(search, "T403")[0] == 1
    assert selected[0] is search[1]
    assert linear_search(selected, "T499")[0] is None
    assert binary_search(search, "T499")[0] is None
    assert binary_search([], "T403") == (None, [])

    # Deliberate invalid use (separate from valid contracts)
    assert linear_search(display, "T406", key=id_key)[0] == 0
    assert binary_search(display, "T406")[0] is None

    # Source unchanged; rebuild after the rule change
    assert TICKETS == source
    selected, display, search = build_views(TICKETS, 7)
    assert ids(display) == ["T403", "T405"]
    assert TICKETS == source


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run tests without -O so assertions are enabled.")
    assignment_checks()
    print("AL05 checks passed.")