# Grading

Every lesson has an assignment. It shows that you can actually do what the lesson promises, not
just that you have read it. The grading criteria are in the assignment itself: what is checked,
what earns full marks and what earns part.

## Course assignments

| Lesson | Assignment | How it is checked |
|---|---|---|
| 0 | Environment check | Output of the check script |
| 1 | Table of leg or arm joints | Instructor |
| 2 | Problems with numerical answers | Answers compared |
| 3 | Putting the robot into a pose | Autograder |
| 4 | Hand to a point within a given accuracy | Autograder |
| 5 | Sequence of poses and a video | Instructor |
| 6 | A pose in which the robot stands on its own | Running the simulation |
| 7 | Walking along a route | Running the simulation |
| — | Final project | Partly autograder, partly instructor |

The course author is now approving the points for each assignment, the pass mark and the
submission rules. They will appear on this page as soon as they are ready.

## Autograding

You can check an autograded assignment yourself before you submit it. The command runs the tests
on your solution and shows which checks failed:

```
python tools/grade.py <lesson number> <path to your solution>
```

The test checks more than the example from the lesson: it uses another joint, another angle or
another point. A solution tuned to the example will not pass.

## Final project and admission to the lab

The final project brings together the skills from lessons 3–6. You submit code with
explanations, a video from the simulator and a short report. The robot must perform a sequence
of poses without falling.

The course is a prerequisite for the lab's projects. A lab staff member decides on admission
based on the final project and the rules on this page.
