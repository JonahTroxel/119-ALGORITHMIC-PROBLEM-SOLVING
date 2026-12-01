# AL05: Filter, Sort, and Search Pipeline

Name: Jonah Troxel
My contribution: I wrote insertion_sort, build_views, the console demo in main.py,
and the tests. search_algorithms.py has copies of my AL04 searches.

## Run

Keep main.py, test_assignment.py, search_algorithms.py, ticket_data.py,
search_support.py, pipeline_support.py, ticket_display.py, and console_style.py together.

    py -3.14 main.py
    py -3.14 test_assignment.py

## Pipeline and Work Notes

- Pipeline: TICKETS -> select_open_tickets (open, days >= minimum) -> selected ->
  age display view (insertion sort by days) and ID search view (sorted by id) ->
  lookup (linear on selected, binary on the ID view).
- One request: With only the source list ready, filter once and linear-scan the
  selected tickets. Binary search would first need an ID sort, and that setup is
  more work than a single scan saves.
- Repeated requests: Build the ID-ordered selection once and keep it. The sort setup
  is paid once, and each later lookup halves the interval. The retained view must be
  rebuilt from TICKETS whenever the threshold or any ticket's status/days changes,
  because its membership and order are a snapshot. All three views share the same
  record dictionaries, so only the lists are new. I didn't time anything.
- Issued change: Raising minimum_days from 4 to 7 left only T403 and T405 selected
  (T402 and T406 dropped out). I changed only the argument and rebuilt; the sort,
  search, equality, and key helpers were untouched, and my earlier checks reran fine.
- Copying/stability or debugging learning: Equal keys keep their input order because
  the shift loop stops on equality (strict >), so T403 stays before T405. ID binary
  search on the age display missed T406 even though it is present, because that view
  isn't ID-ordered.

Short bullets are enough; traces/counts can stay in the console.

## Assistance

I used AI to help write the tests and this README 


## Instructor Comments

[Reserved for instructor feedback.]