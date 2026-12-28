# Final project

## Why this matters

You learned in parts: reading the model, computing the hand position, holding a joint with a PD controller, leading the robot
through poses. While each skill was checked on its own, any mistake lived in one place. A lab project is not like that: you write
one scenario where everything works together, and when the robot jerks you have to work out the cause: the target, the gains, or
a pose outside the joint's range.

The final project checks exactly that. You pick one of three motions, write it, record a video from the simulator and explain in
a short report what happened. It is also what you will be asked at the interview for the lab: show the code and the video, and
tell where it was hard.

## What you will learn

- Choose a project variant and split the motion into poses so that its requirements can be checked with numbers.
- Write a motion scenario for G1: poses, transition time, gains `kp` and `kd`.
- Find from an angle plot why the robot misses a pose or jerks, and fix the cause.
- Run the autograder and explain its messages.
- Record a video from the simulator and describe the result in a report.

## Time

| Part | Time |
|---|---|
| Material | ≈ 30 min |
| Practice | ≈ 3 h |
| Assignment | ≈ 6 h |
| Check yourself | ≈ 30 min |
| Total | ≈ 10 h |

This matches the estimate in the [course syllabus](../syllabus.md). We will refine the real time after a pilot group. You can
submit at any time before the end of the course; there are no hard deadlines.

## What the project is made of

An example. You want G1 to wave. What does that need?

1. **Poses.** Which shoulder and elbow angles make the arm raised, and which bend it more or less (lessons 1 and 4). Joint names
   and ranges come from the model.
2. **Transitions.** The time for one transition and the `smoothstep` curve between poses so the arm does not tear (lesson 5).
3. **Controller.** The torque `kp · (target − angle) − kd · velocity`, clipped to the actuator limit, with the trunk fixed
   (lesson 3).
4. **Checking.** The autograder, an angle plot and the video.

You have written all of it. In the project you put it into one program: `lessons/final/assignment.py`. It needs your `pose_at`
and `follow_trajectory` from lesson 5; the only new thing is the scenario: `VARIANT`, `SEGMENT_TIME` and `WAYPOINTS`.

## Three variants

Pick one. The trunk is fixed, as in lessons 3–5, the motion goes through poses with `smoothstep`, and the last pose equals the
first: the robot returns to where it started.

| Variant | What the robot does | What the autograder checks |
|---|---|---|
| A. Greeting | Raise the right arm above the shoulder, wave, lower it | The hand is at least 0.10 m above the shoulder, and while it is there it travels at least 0.30 m |
| B. Squat | Squat down and stand up, legs moving symmetrically | Both knees bend by at least 1.0 rad, the difference between them is at most 0.2 rad |
| C. Reach | Reach the point (0.36, 0.21, 1.03) m with the left hand and come back | The left hand gets within 0.05 m of the point |

Which one? A is the easiest: few poses and the result is visible at once. B needs attention to leg symmetry. C is harder: start
finding poses for the point with the inverse kinematics from lesson 4, then write the angles you found as a pose.

All variants share the same general requirements: at least 4 poses and 2 joints, a transition of 0.5 to 5 s, the whole motion no
longer than 30 s, angles inside the joint ranges.

## What you submit

Four things:

1. **Code**: `assignment.py` with your `pose_at`, `follow_trajectory`, `VARIANT`, `SEGMENT_TIME` and `WAYPOINTS`. Comments on
   functions and poses are required.
2. **Simulator video**: `my_project.gif`. It appears when you run `assignment.py`. The whole motion is visible, 5–30 s long.
3. **A short report**: `report.md` from the template `lessons/final/report_template.md`. One page: what you got, a table of
   poses, parameters, an angle plot, one problem and how you solved it, what you would do next.
4. **Autograder output**: `python tools/grade.py 8 lessons/final/assignment.py`, in full.

## Practice

Time: ≈ 3 h.

!!! warning "Lessons 3–5 first"
    The project uses your own `pose_at` and `follow_trajectory` from lesson 5. If the lesson 5 autograder does not pass for you,
    start there: a mistake in it breaks the project too.

!!! note "Video without a display"
    On Linux without a display run `MUJOCO_GL=egl python lessons/final/assignment.py`. If the model is not downloaded:
    `python lessons/00-setup/fetch_model.py`.

1. Open `lessons/final/assignment.py` and copy your `pose_at` and `follow_trajectory` from
   `lessons/05-trajectories/assignment.py` into it.

    What you should get: a file without `NotImplementedError`, with `smoothstep` left as it is.

2. Choose a variant and put it in `VARIANT`: `"A"`, `"B"` or `"C"`.

    What you should get: `VARIANT = "A"` (or your letter).

3. Write down from the model the names and ranges of the joints your variant needs (lesson 1): shoulder and elbow for A and C,
   hip and knee for B.

    What you should get: a list of 2–6 joints, each with a minimum and maximum angle in rad.

4. Sketch 4–9 poses on paper: start, key poses and the return. For A that is the lowered arm, the raised arm and two waving poses
   (the elbow bends and straightens). For C find the arm angles with inverse kinematics from lesson 4.

    What you should get: a table of poses, each with the angles of all variant joints, the last pose equal to the first.

5. Write the poses into `WAYPOINTS` as dictionaries and set `SEGMENT_TIME` between 0.5 and 5 s.

    What you should get: `WAYPOINTS` with at least 4 dictionaries with the same keys.

6. Run the autograder: `python tools/grade.py 8 lessons/final/assignment.py`.

    What you should get: messages that say what is wrong, for example "variant A: the right hand must rise above the shoulder".
    Fix them one at a time.

7. Run `python lessons/final/assignment.py`.

    What you should get: `my_project.gif` appears in the folder and the robot goes through all poses without falling.

8. Plot the angle of one joint: target and actual angle. `follow_trajectory` returns times and `qpos` frames: take the angle from
   them and compute the target with `pose_at(t, …)` at the same moments.

    What you should get: a picture where the angle follows the target with a small delay.

9. If the arm jerks or does not reach a pose, change one thing at a time: `SEGMENT_TIME`, then `kp` and `kd`.

    What you should get: a note for the report, "what I changed and what happened", for at least one change.

## Assignment

Why: this shows you can take a small project from idea to video and explain the result. This is where lab work begins.

Time: ≈ 6 h (the "Assignment" part of the Time table).

Do the practice steps for your variant and submit the four things from "What you submit". The points for the project and the
admission threshold are in [grading](../grading.md): the project gives up to 30 points out of 100.

Grading criteria (the points are proposed by the material's author and await approval by the course author). The autograder is
`tests/lessons/test_lesson08.py`: angle tolerance at poses 0.15 rad, angle step per frame under 0.1 rad.

| What we check | Points | How |
|---|---|---|
| Project declaration and poses: variant, number of poses, time, joint ranges (`test_project_declaration`, `test_poses_inside_joint_limits`) | 3 | Autograder |
| Your motion: poses reached, smoothness, the variant requirement (`test_my_motion`) | 6 | Autograder |
| `follow_trajectory` works on other joints, error on a wrong name (`test_follow_trajectory_on_other_joints`, `test_unknown_joint_is_reported`) | 3 | Autograder |
| Video: opens, shows the whole motion and the variant's result, no falls or jerks | 6 | Teacher |
| Report: all template sections, numbers with units, a plot and an honest analysis of a problem | 8 | Teacher |
| Code: comments on functions and poses, nothing extra or commented out | 4 | Teacher |
| **Total** | **30** | |

If the autograder does not pass fully, the points for its part are split in proportion to the passed tests of the group, rounded
down.

??? note "Hint: the test fails with `NotImplementedError`"

    You did not copy `pose_at` or `follow_trajectory` from lesson 5. Copy them whole, with the imports.

??? note "Hint: \"the right hand must rise above the shoulder\""

    Lift the shoulder more. A negative `shoulder_pitch` raises the arm forward and up, and `shoulder_roll` moves it sideways.
    Find a pose with the hand above the shoulder from the hand position (lesson 4) and check the range in the model.

??? note "Hint: the test complains about a jerk or the angle does not reach a pose"

    Increase `SEGMENT_TIME`: in 0.2 s the arm cannot make it. If the angles became `nan`, go back to `kp = 200`, `kd = 8` and clip
    the torque to the actuator limit.

??? note "Hint: \"variant C: the left hand only got within … m of the point\""

    Find the pose for the point with inverse kinematics from lesson 4 for the left hand, then write the angles you got as a pose.
    The point is in world coordinates, with the trunk fixed in the same place as in lesson 4.

The sample solution is with the teacher.

## Check yourself

1. Why can't you just write the angles of the last pose into `data.qpos` and record a video in the project?

    ??? note "Answer"

        Then you would not have checked that the controller can bring the robot to that pose at all: the torque may hit the
        actuator limit and the pose may be outside the joint range. The video must come from torques and `mj_step`.

2. The test says "the right hand barely moves, you need to wave". What do you check in the poses?

    ??? note "Answer"

        That in the waving poses the elbow angle really changes by a visible amount, not 0.05 rad, and that the transitions are
        not too long for the number of waves you need. Change the angles in the poses, not the gains.

3. You doubled `kp` and the arm started to shake. What do you do?

    ??? note "Answer"

        Increase `kd` or go back to the old `kp`. A large `kp` without damping gives oscillations, and you saw that in lesson 3.

4. Why does the test run `follow_trajectory` on joints that are not in your variant?

    ??? note "Answer"

        So the function is real and not fitted to your sequence: a good function works on any combination of model joints and
        reports an error for a wrong name.

5. What should the plot in the report show?

    ??? note "Answer"

        The target and the actual angle of one joint over time. It shows the controller's lag and where the tracking error is
        largest.

## Summary

- You choose a variant and split the motion into poses that can be checked with numbers.
- You write a motion scenario for G1 and tune the transition time and controller gains.
- You find from a plot the cause of a jerk or a missed pose.
- You run the autograder and understand its messages.
- You record a simulator video and describe the result in a report.

Tell us how it went in the [feedback form](../feedback.md): where you got stuck matters most.
