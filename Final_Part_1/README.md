# Final Part 1 - Applied Algorithm Solutions

Name: [Jonah Troxel]

## Run

```powershell
python task_a_badge_scans.py
python task_b_service_routes.py
python task_c_support_ranking.py
python test_part_1.py
```

## Work Notes

- A - Comparison: [A direct scan grows by repeatedly comparing badge IDs, while a set-supported scan averages faster membership checks. The set approach requires extra storage for IDs that it has seen.]
- B - Route: [Route: Breadth-first search finds a route with the fewest graph connections. The graph is an unweighted model of areas and paths, so it does not represent travel time or distance.]
- C - Repair: [Repair: I corrected the ranking to score all candidates before applying the result limit and to order exact score ties by ascending resource ID.]
- C - Limit: [A high weighted-tag score only reflects overlap with the profile tags; it does not prove that a resource is accurate or that an issue was successfully resolved.]
- Debugging/testing: [one useful observation, correction or check]



Keep these brief in your own words. Include any additional assumption needed to
understand your work; detailed results stay in the app/tests.

## Assistance

[I used the Starters and I used AI to help make this README and also occasionally to check my work]

## Instructor Comments

[Reserved for instructor feedback.]