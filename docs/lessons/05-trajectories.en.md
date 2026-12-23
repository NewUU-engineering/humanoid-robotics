# Lesson 5: smooth motion and trajectories

## Why this matters

You want G1 to wave. The simplest plan: set the arm to the "raised" pose and wait. But the controller from lesson 3 sees a
huge angle error and outputs maximum torque at once. The arm tears upward at about 1000° per second, the actuator hits its
torque limit, and on a real robot such a jerk could do damage. People don't move like that: the arm speeds up, travels and
settles gently.

In this lesson you replace one jump of the target with a trajectory, that is, an angle as a function of time. You compare an
abrupt switch, a straight line and a smooth curve, lead the arm through several poses and record a video from the simulator.
No whole-body motion works without smooth trajectories.

## What you will learn

- Explain why an abrupt change of target causes a jerk and maximum torque.
- Write a function that computes the target pose at time `t` from a list of poses with `smoothstep` smoothing.
- Compare an abrupt switch, linear interpolation and a smooth curve on plots of angles, velocities and torques.
- Write a function that leads G1 through a sequence of poses with its trunk fixed.
- Build your own sequence of 4 or more poses and record a video of it from the simulator.
- Find a jerk in a motion on a plot, and the cause of the tracking error.

## Time

| Part | Time |
|---|---|
| Material | ≈ 30 min |
| Practice | ≈ 90 min |
| Assignment | ≈ 100 min |
| Check yourself | ≈ 20 min |
| Total | ≈ 4 h |

This matches the estimate in the [course syllabus](../syllabus.md). We will refine the real time after a pilot group.

## From pose to pose: the trajectory

An example first. You carry a glass of water from one edge of a table to the other. Yank it at full speed and the water
spills. Speed up, glide and stop gently, and the water stays in. A robot needs the same.

A **pose** is a set of joint angles, for example `{"right_elbow_joint": 1.2}`. A **trajectory** is a pose as a function of time,
`q_target(t)`. The controller from lesson 3 does not change. It just receives not one target but a new target at every
simulation step (0.002 s).

Three ways to go from pose A to pose B in time `T`. Let `s = t / T` grow from 0 to 1, and the target angle be
`A + f(s) · (B − A)`.

| Way | `f(s)` | What the target does |
|---|---|---|
| Abrupt | 0 at `s = 0`, 1 at `s > 0` | The target jumps to B at the very first moment |
| Straight line | `s` | The target velocity is `(B − A) / T` at once and drops to zero abruptly at the end |
| Smooth (`smoothstep`) | `3s² − 2s³` | The target velocity grows from zero and comes back to zero |

With `smoothstep` the velocity at the start and at the end of a transition is zero. So the arm doesn't jerk when it starts or
stops. The price: in the middle it moves 1.5 times faster than on a straight line, so don't pick a `T` that is too short.

A sequence of several poses is built from transitions: pose 0 → pose 1 → pose 2. Each transition lasts `segment_time`
seconds, and the target stops for an instant in every pose. That is enough for a wave. If you need continuous velocity in the
poses too, you build more complex curves (splines); that is outside this course.

!!! note "Why the angle lags behind the target"

    The joint angle is not equal to the target: the controller produces torque only when there is an error. While the target
    moves, a tracking error remains. The faster the motion, the larger it is. So a smooth motion with a long `T` is tracked more
    accurately.

## How G1 follows a trajectory

All the machinery from lesson 3 stays: `torque_mode(model)` switches off the built-in actuators and collisions,
`hinge_joints(model)` returns addresses and torque limits, `step_with_pinned_base(model, data, base)` takes a step and holds the
trunk. The only new thing is that at every step the target comes from `pose_at(data.time, waypoints, segment_time)`.

Two details that are easy to trip on:

- At the start of the motion the robot must already stand in the first pose. We write its angles straight into `data.qpos` and
  call `mujoco.mj_forward`. That is fine once at the start, because the motion afterwards is honest physics.
- Joints that are not in the poses stay where they were at the start. Hold them with the same controller, or they go limp.

You don't need to record every step: one frame every 0.02 s is enough, that is 50 frames/s. `g1course.video` assembles a GIF
animation from such frames.

!!! warning "Video needs OpenGL"

    Frames are rendered with `mujoco.Renderer`. On Windows and macOS it works at once. On Linux without a display, run with
    `MUJOCO_GL=egl` (it needs the EGL library from the graphics driver, package `libegl1`). If recording fails, the notebook
    and the autograder still work: the video is needed only to hand in the assignment.

## Practice

Takes ≈ 90 min. Notebook: `lessons/05-trajectories/practice.ipynb`. You need the G1 model from lesson 0 and the functions of lesson 3.

!!! warning "Run from the repository root and in the `.venv` environment"

    If `third_party/mujoco_menagerie` is missing, run `python lessons/00-setup/fetch_model.py`.

1. Open the notebook: `jupyter notebook lessons/05-trajectories/practice.ipynb`.
   What you should get: the notebook "Занятие 5. Резкий переход и плавная траектория" opens in the browser.
2. Run the first three cells in order (Shift+Enter): imports, target functions and the `run` function.
   What you should get: the cells run without errors, `SHOW_VIEWER = False`, `RECORD_VIDEO = False`, no window opens.
3. Run the cell "Резко, по прямой и плавно" (abrupt, straight, smooth).
   What you should get: three plots (angle, velocity, torque) for the right elbow. The "резко" (abrupt) curve goes to 1.2 rad almost
   vertically, and its torque sits at the 25 N·m limit. The "по прямой" (straight) and "плавно" (smooth) curves are gentle.
4. Run the cell with the numbers.
   What you should get: for "резко" the peak velocity is about 18 rad/s and the tracking error is above 1 rad; for the other two
   the peak velocity is below 2 rad/s, the peak torque is about 1.5 N·m and the tracking error is below 0.1 rad.
5. Find on the velocity plot how "по прямой" differs from "плавно" at the start and the end of the transition.
   What you should get: for "по прямой" the velocity rises at once at the start; for "плавно" it grows from zero and falls to zero at the end.
6. Run the "wave" cell (section 5).
   What you should get: a plot with three angles of the right arm. The solid curves follow the dashed targets and almost touch them
   at 1, 2 and 3 s.
7. Run the "Своя последовательность" (your own sequence) cell, then change the angles or `MY_SEGMENT_TIME` and run it again.
   What you should get: solid angle curves without jerks follow the dashed targets, and the "наибольший шаг угла между кадрами" (largest angle step between frames) number is below 0.1 rad. Reduce
   `MY_SEGMENT_TIME` to 0.2 s: the "ошибка слежения" (tracking error) number grows and the solid curves visibly lag behind the dashed poses.
8. Optional: set `RECORD_VIDEO = True` in the first code cell and run that cell again (the value is read from there), then
   rerun the last cell and open `my_wave.gif`.
   What you should get: a file `my_wave.gif` in the notebook folder `lessons/05-trajectories/`; G1 raises the right arm and waves the forearm.
   If an OpenGL error appears instead, see the warning above.

## Assignment: a sequence of poses and a video

This checks the items "Write a function that computes the target pose…", "Write a function that leads G1…" and "Build your own
sequence…". Takes ≈ 100 min.

Why: this is how gestures and poses are given to a robot, and a video shows the result without debugging by numbers. The functions from the assignment will be useful in later lessons.

Starter file: `lessons/05-trajectories/assignment.py`. Do three things.

1. Finish `pose_at(t, waypoints, segment_time)`: the target pose at time `t`. Inside a transition between neighbouring poses
   the angles follow the ready-made `smoothstep`. Before the start and after the end it returns the first and the last pose.
   Return a new dictionary and do not modify the original poses.
2. Finish `follow_trajectory(model, data, waypoints, segment_time, kp, kd)`: lead the robot through the poses as described above.
   Return an array of times and an array of `qpos` frames every 0.02 s. An unknown joint name must raise an error.
3. Fill in `MY_WAYPOINTS`: your sequence of at least 4 poses and 2 joints (a squat, a gesture, a bow: your choice). Run
   `python lessons/05-trajectories/assignment.py` and you get the video `my_motion.gif`. On Linux without a display use
   `MUJOCO_GL=egl python lessons/05-trajectories/assignment.py`.

Take joint names and allowed angles from the model (lesson 1). A self-check example: the right arm from the notebook,
`kp = 200`, `kd = 8`, `segment_time = 1`.

Check the functions with your own command: `python tools/grade.py 5 lessons/05-trajectories/assignment.py`. The test checks more
than the example: it uses a squat and a left-arm motion with the waist. A solution fitted to the example will not pass.

Hand in: the file `assignment.py`, the full output of `tools/grade.py` and the file `my_motion.gif`.

Grading criteria (the assignment is worth 9 points under [grading](../grading.md)). The functions are checked by the test
`tests/lessons/test_lesson05.py`: angle tolerance in the poses 0.15 rad, angle step per frame below 0.1 rad. The instructor grades the video.

| What we check | Full score | Partial score |
|---|---|---|
| `pose_at`: ends, middle of a transition, `smoothstep`, new dictionary (tests `test_pose_at_*`) | 3: all tests pass | 2: all pass except `test_pose_at_is_smooth_between_poses` (for example, linear interpolation); 1: only `test_pose_at_nodes_and_clamping` passes |
| `follow_trajectory`: angles in the poses, smoothness, other joints and trunk stay, error for a wrong name | 3: all tests pass | 1: both cases of `test_follow_trajectory_reaches_every_pose` pass, the other tests don't |
| Your own sequence: at least 4 poses and 2 joints, the video opens, the motion is smooth, no falling or jerks | 3: all done | 1: there is a video, but the motion is jerky or there are fewer than 4 poses |

??? note "Hint: the test fails with `NotImplementedError`"

    You did not replace `raise NotImplementedError(...)` with your code. Start with `pose_at`: find the transition number
    `k = int(t // segment_time)` (at most the number of transitions minus 1), then `s = (t − k · segment_time) / segment_time`.

??? note "Hint: `pose_at` always returns the first pose or fails at the end"

    Clamp the transition number: `k = min(max(k, 0), len(waypoints) − 2)`. After the end you then stay in the last transition,
    where `smoothstep` has already returned 1.

??? note "Hint: the arm jerks at the start or the angles don't reach the poses"

    The robot must start in the first pose: write its angles into `data.qpos` and call `mujoco.mj_forward`. Check the transition
    time too: in 0.2 s the arm can't keep up, take 1 s or more.

??? note "Hint: the angles became `nan`"

    `kd` is too large or the torque is not clipped to the actuator limit. Take `kp = 200`, `kd = 8` and clip the torque with `numpy.clip`.

## Check yourself

1. Why does the torque hit the actuator limit at once when the target changes abruptly?

    ??? note "Answer"

        The torque is `kp · error`. At the moment of the jump the error equals the whole length of the motion, and `kp · error`
        is above the limit. The actuator gives its maximum until the error shrinks.

2. The `smoothstep` curve has a velocity 1.5 times higher than a straight line in the middle of a transition with the same duration. Why use it then?

    ??? note "Answer"

        Its velocity is zero at the start and at the end: the arm doesn't jerk when it starts or stops. A straight line gives a
        jump in target velocity at both ends. The price of smoothness is a higher velocity in the middle.

3. You halved `segment_time`. What happens to the tracking error?

    ??? note "Answer"

        It grows: the target moves twice as fast, and the controller lags by an amount proportional to the target velocity. A fast
        motion needs a larger `kp` (raise `kd` too for stability) or more time.

4. Why can the angles of the first pose be written into `data.qpos` at the start of `follow_trajectory`, when writing to `qpos` was a mistake in lesson 3?

    ??? note "Answer"

        Here we set the initial state once, and the motion itself goes through torques and `mj_step`. In lesson 3 writing to
        `qpos` replaced the control itself and didn't show whether the pose was reachable.

5. The angle plot shows a step at 2 s, although the poses were set smoothly. What do you check first?

    ??? note "Answer"

        That `pose_at` switches to the next segment correctly: the transition number `k` and the time inside the transition
        `t − k · segment_time`. A typical mistake: the time inside the transition is counted from the start of the whole motion.

## Summary

- You explain that an abrupt change of target causes a jerk and maximum torque, while a trajectory speeds a link up and slows it down.
- You write `pose_at`: a target over time with a `smoothstep` curve between poses.
- You read plots of angle, velocity and torque and compare three ways of making a transition.
- You lead G1 through a sequence of poses with its trunk fixed and check the solution with the autograder.
- You record a video of your own sequence from the simulator.

Tell us how it went in the [feedback form](../feedback.md): where you got stuck matters most.
