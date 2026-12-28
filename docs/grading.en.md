# Grading

Every lesson has an assignment. It shows that you can actually do what the lesson promises, not
just that you have read it. The grading criteria are in the assignment itself: what is checked,
what earns full marks and what earns part.

## Points for assignments

The whole course gives 100 points. Points are distributed by difficulty: the more work an
assignment takes, the more points it gives. If you hand in all assignments of lessons 0–7 for
full marks, you get 70 points, so the pass mark is reachable without the final project. The
project gives another 30 points.

| Lesson | Assignment | How it is checked | Points | Mandatory |
|---|---|---|---|---|
| 0 | Environment check | Output of the check script | 5 | yes |
| 1 | Table of leg or arm joints | Instructor | 8 | yes |
| 2 | Problems with numerical answers | Answers compared | 8 | no |
| 3 | Putting the robot into a pose | Autograder | 12 | yes |
| 4 | Hand to a point within a given accuracy | Autograder | 12 | yes |
| 5 | Sequence of poses and a video | Instructor | 9 | no |
| 6 | A pose in which the robot stands on its own | Running the simulation | 9 | no |
| 7 | Walking along a route | Running the simulation | 7 | no |
| — | Final project | Partly autograder, partly instructor | 30 | no |
| | **Total** | | **100** | |

The points for parts of an assignment (what is checked, what earns full marks and what earns
part) are in the criteria table in the assignment itself.

## Pass mark

The course is passed if both conditions hold:

1. You scored at least 70 points out of 100.
2. For each mandatory assignment (lessons 0, 1, 3 and 4) you scored at least half of the
   points. These lessons are the base for all the others.

## Submitting and resubmitting

- Draft scheme, not final: you submit an assignment as a pull request to a separate
  repository for student answers, and autotests run on the pull request. Who creates the
  repository and where the tests run is not decided yet. The instructor will announce the
  final procedure.
- You can submit labs at any time until the end of the course. There are no hard deadlines per
  lesson.
- You can resubmit each assignment 2 times after the first attempt. The best result counts.

## Autograding

You can check an autograded assignment yourself before you submit it. The command runs the tests
on your solution and shows which checks failed:

```
python tools/grade.py <lesson number> <path to your solution>
```

The test checks more than the example from the lesson: it uses another joint, another angle or
another point. A solution tuned to the example will not pass.

## Final project and admission to the lab

The final project brings together the skills from lessons 3–5. You submit code with
explanations, a video from the simulator and a short report. The robot must perform a sequence
of poses without falling.

The course is a prerequisite for the lab's projects. You are admitted to a project if:

1. the course is passed: at least 70 points out of 100 and the mandatory assignments done;
2. you passed an interview with the head of the lab, Alexander Kapitonov.

The final project is not required for admission, but its points help you reach 70. Alexander
Kapitonov decides on admission after the interview.
