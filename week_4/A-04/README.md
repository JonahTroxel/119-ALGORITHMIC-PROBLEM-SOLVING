# AL04: Search Contracts and Correctness

Name: [Jonah Troxel]
My contribution: [I wrote and tested linear_search and binary_search, the demos in
main.py, and the assertions in test_assignment.py. I started from the optional starter
files and the supplied support modules.]

## Run

Keep main.py, test_assignment.py, ticket_data.py, search_support.py,
ticket_display.py, and console_style.py together.

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

## Contract and Work Notes

- Ordering precondition: [why the original-list T401 binary search failed] Binary search only works if the list is ascending under the
  same key being searched, because each comparison discards half the list. On the
  original list, T401 is at position 1. The first midpoint (T405) correctly sends the
  search left, but the next midpoint is T403 at position 0, and T401 is smaller, so the
  search discards everything from position 0 onward, including the position where T401
  actually is.
- Result agreement: [why positions can differ; how duplicate categories are handled]Both searches find the same ticket, but positions are relative to
  the list searched. T403 is position 0 in the original list and position 2 in the
  ID-sorted view. Category repeats, so the policy is "any match": linear returns the
  first one it meets, binary may return a different record with the same category.
- Reflection/debugging/learning: [brief observation; append as useful]My first sort_records accidentally sorted TICKETS in place, which
  made the T401 failure demo disappear because the "unsorted" list was already sorted. I fixed it by making it so it didn't sort TICKETS

The two small traces can stay in console output. No separate report or essay.

## Assistance

[I used AI to help with writing the tests and the REAMDME]

## Instructor Comments

[Reserved for instructor feedback.]