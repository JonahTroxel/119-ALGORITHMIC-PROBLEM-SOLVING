"""Unfinished test prompts; replace the final stop with your own focused checks."""

from copy import deepcopy
from main import linear_search, binary_search, sort_records
from ticket_data import TICKETS
from search_support import id_key, category_key


def assignment_checks():
    """Check independent expected answers, boundaries, traces, and input preservation."""
    # MONDAY: use a separate fixture copy and an independently expected found ID.
    # Check missing, empty, singleton, first/last ID, and valid position zero.
    # Prepare ID order for binary tests. Check absent below/between/above IDs.
    # Check trace contents include the matching visit and actual input values.
    # TUESDAY: use category order and accept any matching duplicate category.
    # Check unchanged input order/fields, including after unsuccessful searches.
    # Separately demonstrate T401's deliberate invalid-order miss on TICKETS.
    # Agreement between two implementations alone is not an independent oracle.
    
    tickets = sort_records(TICKETS)
    answer, trace = linear_search(TICKETS, "T403", key=id_key)
    print(f"Linear search T403: {answer} \ntrace: {trace}")

    answer, trace = linear_search(TICKETS, "T499", key=id_key)
    print(f"Linear search T499: {answer} \ntrace: {trace}")

    answer, trace = binary_search(tickets, "T403", key=id_key)
    print(f"Binary search T403: {answer} \ntrace: {trace}")

    answer, trace = binary_search(tickets, "T499", key=id_key)
    print(f"Binary search T499: {answer} \ntrace: {trace}")

    answer, trace = linear_search(TICKETS, "T401", key=id_key)
    print(f"Linear search T401: {answer} \ntrace: {trace}")

    answer, trace = binary_search(TICKETS, "T401", key=id_key)
    print(f"Binary search T401: {answer} \ntrace: {trace}")
    
    answer, trace = linear_search(tickets, "T406", key=id_key)
    print(f"Linear search T406: {answer} \ntrace: {trace}")

    answer, trace = binary_search(tickets, "T406", key=id_key)
    print(f"Binary search T406: {answer} \ntrace: {trace}")
    # raise NotImplementedError("Replace these prompts with your completed assertions.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run tests without -O so assertions are enabled.")
    assignment_checks()
    print("AL04 checks passed.")