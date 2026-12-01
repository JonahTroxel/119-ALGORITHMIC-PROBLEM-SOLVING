# AL09: Explainable Resource Ranking and Integrity

Name: [Jonah Troxel]
Partner(s): [Garrett Hickie]
My contribution: [because of some the strange schedule we all work somewhat separately on each stage, however I used Sarah's tests]

## Run

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

The final app runs stage 3, taught Monday, November 30. This one README covers
the full assignment across Weeks 7-8.

## Work Notes

- Representation: Resource tags identify the subjects covered by each learning resource, while the profile shows the topics currently being studied. This format does not evaluate the quality of a resource or capture every detail of its content.


- Scoring/ranking: I started by using sets to identify the number of unique shared tags and calculate the Jaccard similarity. For the lists ["queues", "collections"] and ["queues", "stacks"], there is 1 shared tag and 3 total unique tags. This results in a Jaccard score of 1/3, which is approximately 0.333. 

When all tags have equal weights, LR002 and LR003 both receive a score of 0.333. Since ties are resolved by ascending ID, LR002 is ranked ahead of LR003. However, when the tag "queues" is assigned a weight of 4, LR003 receives a matched weight of 4 and a total union weight of 6. This results in a score of 4 / 6, or approximately 0.667. As a result, the top two recommendations change from LR013 and LR002 to LR013 and LR003.


- Limits/integrity: In the State 3 missing-tag experiment, I removed the topic tags from LR013 in a separate copy of the catalog. With equal weights, the top recommendations changed from LR013 and LR002 to LR002 and LR003. The resource itself remained the same, but its associated topics were changed. This shows that the recommendations rely on the accuracy and completeness of the available metadata.

For the title-only experiment, I changed only the title of LR013 in another copy of the original catalog. The recommendation IDs, ranking order, and scores stayed the same because the scoring process is based on tags rather than titles. However, the metadata fingerprint changed because the title is included in the metadata snapshot.


- Learning/debugging:  I learned that converting the inputs into sets ensures duplicate tags are not counted more than once. I also included a check for empty unions before performing division and confirmed that the functions leave the original inputs unchanged.

I also discovered that assigning different weights to tags can affect the recommendation rankings, even when the resource tags themselves stay the same. Having a specific tie-breaking rule is important because it ensures that tied results are ranked consistently rather than relying on the original catalog order.

While testing Stage 2, I fixed an empty-union test to make sure both collections were actually empty. During Stage 3, I learned to distinguish between important changes to metadata and changes that do not affect the results, such as reordering. After completing the controlled-change and fingerprint tests, all selected Stage 3 checks passed.


- Collaboration: I completed the work independently, using the provided program output and testing framework to check the expected scores, recommendation rankings, cutoff ties, changes caused by weighting, metadata experiments, and various edge cases.

Keep these brief in your own words. Detailed evidence stays in your app and tests.

## Assistance

[I used AI to help me with writing out this README]

## Instructor Comments

[Reserved for instructor feedback.]