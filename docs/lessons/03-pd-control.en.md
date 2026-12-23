# Lesson 3: joint control and the PD controller

## Why this matters

You told a robot arm to rise 60° and let go. The arm reached the angle, flew past it, swung back and trembled for another
second. Another time it didn't get there at all: it lacked the strength to lift its own weight. That is control without a
controller. Every humanoid motion, from waving a hand to taking a step, comes down to one question: what torque should I
apply to the joint right now so it reaches the target angle quickly and without wobbling?

In this lesson you write the controller that answers that question, see on plots what its coefficients do, and put G1 into a
given pose. In lessons 4–6 you will move arms and the whole body, and a controller like this one runs underneath all of it.

## What you will learn

- Write a PD controller: a function that returns a torque from the angle, the velocity and the target.
- Explain what the coefficients `kp` and `kd` do.
- Compare three regimes on an angle plot: too weak, oscillating and well tuned.
- Tune `kp` and `kd` so that a joint reaches the target with an error below 0.05 rad.
- Write a function that puts G1 into a given pose with its trunk fixed.
- Find the cause of the leftover angle error under gravity.

## Time

| Part | Time |
|---|---|
| Material | ≈ 40 min |
| Practice | ≈ 120 min |
| Assignment | ≈ 120 min |
| Check yourself | ≈ 20 min |
| Total | ≈ 5 h |

This matches the estimate in the [syllabus](../syllabus.md). We will refine the real time after the pilot group.

## How a joint gets its torque

An example first. You hold a door with a spring closer. If the door is open 90° and you want 0°, the closer pushes harder than
when it is open 10°. That is the **proportional** part of a controller. But a door that flies toward the frame fast will slam.
A good closer also brakes the door harder the faster it moves. That is the **derivative** part.

Now precisely. **Torque** (in newton-metres, N·m) is the "turning force" around the joint axis. The **angle** `q` is measured in
radians (rad): 1 rad ≈ 57°, and π rad = 180°. The **velocity** `dq` is the angular velocity in rad/s. The **target** `q_target` is the angle to reach.

A PD controller (P for proportional, D for derivative) computes the torque `τ` like this:

```
τ = kp · (q_target − q) + kd · (dq_target − dq)
```

- `kp` sets how hard the controller pulls toward the target. Unit: N·m/rad.
- `kd` sets the braking. Unit: N·m·s/rad. If the target stands still, `dq_target = 0` and the second bracket becomes
  `−kd · dq`: the faster the joint moves, the harder it is braked.

You will see the effect of different values on plots in the practice. In short:

| Setting | What the plot shows |
|---|---|
| `kp` small | The joint creeps toward the target and may not reach it |
| `kp` large, `kd = 0` | The joint overshoots the target and swings |
| `kp` large, `kd` moderate | Fast and smooth arrival at the target |
| `kd` too large | The joint "sticks" and takes long to arrive |

!!! note "Why the angle doesn't reach the target exactly"

    Gravity pulls the links down. The controller produces torque only when there is an error, so at rest a small
    error `q_target − q` remains, at which the controller's torque balances the weight. The larger `kp`, the smaller this leftover error.

## How G1 accepts a torque

In the G1 model from MuJoCo Menagerie every joint has a position-type actuator: it already contains a built-in PD controller
(gain 500 N·m/rad). We want to write our own, so in this lesson the built-in one is switched off. The ready-made
function `torque_mode(model)` from the `g1course.control` package does that: it zeroes the actuator gains, disables collisions (the robot
"hangs" on a rig and its feet don't touch the floor) and makes the trunk very heavy so that it stays in place. You apply the torque yourself through `data.qfrc_applied`: it is the array
of forces and torques that MuJoCo adds to the joints on the next step. It is indexed by the joint's degree-of-freedom address
(`dofadr`, not to be confused with the angle address in `qpos`).

Other ready-made helpers:

- `hinge_joints(model)` returns a dictionary `{joint name: (address in data.qpos, address in data.qvel, torque limit)}`. The torque limit comes from the joint's actuator (25 N·m for the shoulder, 139 N·m for the knee).
- `step_with_pinned_base(model, data, base)` runs one simulation step and puts the trunk back at `base`.

In this model G1 has 29 hinge joints (an angle in `qpos` and a velocity in `qvel` for each) and one free joint of the trunk. The simulation step is 0.002 s.

!!! warning "Too large a kd breaks the simulation"

    Light joints (the wrists) have small inertia. If `kd · 0.002 s` is larger than twice the joint's inertia,
    the computation diverges: angles become `nan` and the robot "explodes". Then reduce `kd`. The lesson tests use `kp = 200`, `kd = 8`, which is stable on all G1 joints.

## Practice

Takes ≈ 120 min. Notebook: `lessons/03-pd-control/practice.ipynb`. You need the G1 model from lesson 0.

!!! warning "Run from the repository root and inside the `.venv` environment"

    The notebook and the tests find the model by the path from lesson 0. If `third_party/mujoco_menagerie` is missing, run `python lessons/00-setup/fetch_model.py`.

1. Open the notebook: `jupyter notebook lessons/03-pd-control/practice.ipynb`.
   What you should get: the notebook "Lesson 3. PD controller…" opens in the browser.
2. Run cells 1–3 in order (Shift+Enter): imports, the `pd_control` function, the `simulate` function.
   What you should get: the cells run without errors, `SHOW_VIEWER = False`, no window opens.
3. Run the cell with the plot "for different coefficients".
   What you should get: a plot with four curves and a dashed target line at 1.0 rad. The "good" curve reaches the target fast without overshoot, the "no D" curve overshoots by 0.5 rad and swings, the "weak P" curve falls short.
4. Run the cell with the numbers.
   What you should get: for the "good" controller the overshoot is below 0.02 rad and the time to enter the ±0.05 rad band is about 0.2 s.
5. In the "Your own coefficients" cell pick `my_kp` and `my_kd` so that the final error is below 0.05 rad and the overshoot is below 0.1 rad.
   What you should get: a plot without visible swinging and a line `ошибка в конце, рад:` ("final error, rad") with a number below 0.05 in absolute value.
6. In the first cell change the joint: `JOINT = "left_shoulder_pitch_joint"`, `TARGET = -1.0`, and rerun cells 1, 3 and 4 (the plots and the numbers).
   What you should get: plots for another joint; the "weak P" curve keeps a noticeable error because of the arm's weight.
7. Optional: set `SHOW_VIEWER = True` and run the last cell.
   What you should get: a window with G1, the left elbow bends. On macOS run with `mjpython` instead of `python`.

## Assignment: put G1 into a pose

Checks the items "Write a PD controller…" and "Write a function that puts G1 into a given pose…". Takes ≈ 120 min.

Why: this is how poses are set for all robot motions. The function you write is needed in lessons 5 and 6.

Starter file: `lessons/03-pd-control/assignment.py`. Complete two functions in it.

1. `pd_control(q, dq, q_target, kp, kd, dq_target=0.0)` returns the torque by the PD formula.
2. `hold_pose(model, data, pose, kp, kd, duration)` puts the robot into the pose `pose` (a dictionary `{joint name: angle in rad}`) and holds it for `duration` seconds of simulation. Joints not listed in `pose` stay where they are. The trunk is fixed. Take joint names from the model (lesson 1), for example `left_elbow_joint`.

A self-check example: `pose = {"left_elbow_joint": 1.0, "right_shoulder_pitch_joint": -0.8}`, `kp = 200`, `kd = 8`, `duration = 3`.

Check your solution with your own command: `python tools/grade.py 3 lessons/03-pd-control/assignment.py`. The test checks more than the example: it uses other joints and angles, for example the knee, the waist and the wrist. A solution tuned to the example won't pass.

Submit: the `assignment.py` file and the full output of `tools/grade.py`.

Grading criteria (the assignment is worth 12 points per [grading](../grading.md)). The test `tests/lessons/test_lesson03.py` checks them: angle tolerance 0.1 rad, final velocity below 0.1 rad/s, simulation time 3 s.

| What we check | Full score | Partial score |
|---|---|---|
| `pd_control`: formula, target velocity, zero at the target (tests `test_pd_control_*`) | 3: both tests pass | 1: only the "zero at the target" test passes |
| `hold_pose` brings joints to the target (3 cases in `test_hold_pose_reaches_target`) | 6: 2 per pose, angle within tolerance and the joint has stopped | 1 per pose: angle within tolerance but the joint still moves |
| The other joints stay, the trunk is fixed (`test_other_joints_stay_and_base_is_pinned`) | 2: passes | 0 |
| An unknown joint name is reported with an error (`test_unknown_joint_is_reported`) | 1: passes | 0 |

??? note "Hint: the test fails with `NotImplementedError`"

    You haven't replaced `raise NotImplementedError(...)` with your code. Start with `pd_control`: it is one line.

??? note "Hint: angles became `nan` or the robot "exploded""

    `kd` is too large or the torque isn't clipped to the actuator limit. Take `kp = 200`, `kd = 8` and clip the torque with `numpy.clip` to the limit from `hinge_joints`.

??? note "Hint: the angle falls short of the target by 0.1 rad or more"

    You forgot to switch off the built-in actuators: call `torque_mode(model)` at the start of `hold_pose`. Also check the sign: the torque must be `kp * (target − angle)`, not the other way round.

## Check yourself

1. What does the term `kd · (dq_target − dq)` do when `dq_target = 0`?

    ??? note "Answer"

        It creates a torque against the velocity: the faster the joint moves, the harder it is braked. That is why swinging dies out.

2. You doubled `kp` and left `kd` as it was. What will you most likely see on the plot?

    ??? note "Answer"

        The joint reaches the target faster but overshoots more and swings longer: relatively, there is less braking.

3. The joint angle stops 0.04 rad below the target even though the controller is well tuned. What is the cause and how do you reduce the error?

    ??? note "Answer"

        Gravity pulls the link down, and the controller balances it with torque only when the error is nonzero. A larger `kp` reduces the error (raise `kd` as well to stay stable).

4. Why must `hold_pose` call `mujoco.mj_step` instead of simply writing the target angles into `data.qpos`?

    ??? note "Answer"

        Writing to `qpos` is teleportation, not control: it uses no torque and doesn't show whether the pose is reachable. The test checks that the simulation ran for `duration` seconds.

5. Why does `hold_pose` clip the torque to the actuator limit?

    ??? note "Answer"

        A real actuator has a maximum torque (25 N·m at the G1 shoulder). Without clipping the controller would "promise" more than the hardware can deliver, and the plot would be unrealistically good.

## Summary

- You write a PD controller: torque equals `kp · angle error + kd · velocity error`.
- You explain that `kp` pulls toward the target and `kd` damps swinging, and you spot overshoot and "stickiness" on a plot.
- You tune the coefficients so the error is below 0.05 rad.
- You put G1 into a pose with a fixed trunk and check your solution with the autograder.
- You know why an angle error remains under gravity.

Tell us how it went in the [feedback form](../feedback.md): especially where you got stuck.
