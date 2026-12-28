# Lesson 7: running a ready-made walking controller

## Why this matters

You want the robot to walk to a table. Writing humanoid walking from scratch is a year of work for a research group: you have to keep balance on two legs that take turns leaving the floor. But there is no need to start from scratch. Unitree publishes an open neural network that already knows how to walk, and all you have to do is tell it where to go and how fast. Real projects work the same way: a ready-made walking controller runs underneath, and your program on top sends it commands.

In this lesson you run such a policy in MuJoCo on an ordinary CPU, see how the robot responds to velocity commands, and write a program that leads G1 along a route from point to point.

## What you will learn

- Run the ready-made G1 walking policy and give it a forward speed, a sideways speed and a turn rate.
- Explain what the policy receives as input and what it returns.
- Name the policy's source, its license and its pinned version.
- Compare the commanded speed with the real one and find the command limit at which the robot walks steadily.
- Write a function that turns the robot's position and a target into a velocity command.
- Lead G1 along a route of several points and explain why walking "blind" does not work.

## Time

| Part | Time |
|---|---|
| Material | ≈ 30 min |
| Practice | ≈ 60 min |
| Assignment | ≈ 75 min |
| Check yourself | ≈ 15 min |
| Total | ≈ 3 h |

This matches the estimate in the [course syllabus](../syllabus.md). We will refine the real time after the pilot group.

## Where the policy comes from

A **policy** is a function that looks at what the robot "senses" and says what to do. Here it is a small neural network trained in a simulator with reinforcement learning: thousands of virtual robots practiced walking and not falling until they learned. We do not train anything in this course; we need the finished result.

| What | Value |
|---|---|
| Source | the [unitree_rl_gym](https://github.com/unitreerobotics/unitree_rl_gym) repository by Unitree Robotics, file `deploy/pre_train/g1/motion.pt` |
| Pinned version | commit `276801e46c5d433564f24658bac64f254b7d2d4b` (25 Jul 2025) |
| SHA-256 checksum | `cf668f75b90d1abf73d2b87612a6e76bccc61ff7e083b63582d3f6aaa3c1759d` |
| License | [BSD 3-Clause](https://github.com/unitreerobotics/unitree_rl_gym/blob/276801e46c5d433564f24658bac64f254b7d2d4b/LICENSE): you may use and redistribute it, including commercially, if you keep the license text and the copyright notice and do not use Unitree's name to promote your work |
| Robot model | `unitree_g1` from [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie), commit `0b8773ab17a2472e819ac366cd9f73d4df352435`, also BSD 3-Clause (Unitree Robotics) |

The script `lessons/07-walking/fetch_policy.py` downloads exactly this version and checks the checksum. So every student has the same policy and results are reproducible.

!!! note "This is not legal advice"

    We read the license texts: both are the standard BSD 3-Clause. The decision about using them in a paid course belongs to the course author.

### What the policy receives and returns

The policy receives 47 numbers, 50 times per second:

| What | Numbers |
|---|---|
| Angular velocity of the trunk (gyroscope), multiplied by 0.25 | 3 |
| Direction of gravity in the trunk frame (this is how the policy feels tilt) | 3 |
| The command `(vx, vy, wz)`, multiplied by `(2, 2, 0.25)` | 3 |
| Angles of the 12 leg joints relative to the "standing pose" | 12 |
| Velocities of the 12 leg joints, multiplied by 0.05 | 12 |
| The action the policy returned on the previous step | 12 |
| `sin` and `cos` of the gait phase (the step period is 0.8 s) | 2 |

It returns 12 numbers: corrections to the leg joint angles. Target joint angle = `0.25 · action + standing angle`. Then the PD controller you know from [lesson 3](03-pd-control.md) computes the torque as `kp · (target − angle) − kd · velocity`, with the gains from the file `deploy/deploy_mujoco/configs/g1.yaml` in the same repository (for example, the knee uses `kp = 150`, `kd = 4`).

Inside the policy there is an LSTM layer of 64 neurons: a neural network with memory. It remembers previous steps, which makes the steps rhythmic rather than jerky. The `.pt` file is an ordinary zip archive of weights. We read it and compute the network with NumPy (see `src/g1course/walking.py`), so you do not need to install PyTorch.

### The velocity command

A command is three numbers in the trunk frame:

- `vx`: forward speed, m/s (negative means backward);
- `vy`: sideways speed to the left, m/s;
- `wz`: turn rate around the vertical axis, counterclockwise, rad/s.

The policy was trained on the range from −1 to 1. We chose cautious limits inside which the robot walked for 2 minutes in a row without falling in our tests: `|vx| ≤ 0.6 m/s`, `|vy| ≤ 0.3 m/s`, `|wz| ≤ 0.8 rad/s`. The `Walker` class clips the command to these limits itself.

### What we changed in the model

The policy was trained on a different version of G1: 12 joints, with the arms and the waist welded to the trunk. The Menagerie G1 has 29 joints, so:

- the policy drives the 12 leg joints;
- the waist and arms (17 joints) are held in the zero pose by a PD controller (`kp = 200`, `kd = 10`);
- the Menagerie actuators are position actuators with a built-in controller. We turn them into torque actuators: the `ctrl` signal is directly the torque in N·m, and the torque limit stays as in the model;
- a little friction is added to all joints (damping 0.001 and dry friction 0.1), as in the model the policy was trained on.

`Walker` does all this when you create it. Physics runs with a 0.002 s step, and the policy answers every 10 steps, that is, every 0.02 s.

### How the robot knows where it is

The policy does not need coordinates: it only hears its own joints, the gyroscope and the tilt. But your program, which leads the robot to a point, needs a position and a heading. In the simulator you can read them directly: `walker.pose()` returns `(x, y, heading)` of the pelvis. A real robot needs a separate localization system for this. That is the next level.

## Practice

Takes ≈ 60 min. Notebook: `lessons/07-walking/practice.ipynb`. You need the G1 model from lesson 0 and the policy.

!!! warning "Run from the repository root and in the `.venv` environment"

    First download the policy: `python lessons/07-walking/fetch_policy.py`. The script takes one policy file and the license file from the Unitree repository (about 150 KB) and puts them in `third_party/unitree_rl_gym/`. Do not add this folder to git.

!!! note "No graphics card needed"

    Everything runs on the CPU. 20 seconds of walking take about 1 second to compute.

1. Download the policy: `python lessons/07-walking/fetch_policy.py`.
   Expected result: the last lines are `Готово: …/motion.pt` and `Коммит unitree_rl_gym: 276801e46c5d433564f24658bac64f254b7d2d4b` (the script prints in Russian).
2. Start walking: `python lessons/07-walking/walk.py`.
   Expected result: a line `Прошло 10.0 с симуляции. Таз в точке x = 5.04 м, y = 0.53 м, курс 11°.` (10.0 s of simulation, pelvis at x = 5.04 m, y = 0.53 m, heading 11°) and an average speed of about 0.51 m/s. The numbers may differ in the hundredths.
3. Give a turn: `python lessons/07-walking/walk.py --vx 0.4 --wz 0.3 --seconds 8`.
   Expected result: the robot walks along an arc to the left, the final heading is about 137°, and the average speed along the straight line is about 0.31 m/s.
4. Go over the limit: `python lessons/07-walking/walk.py --vx 3`.
   Expected result: a message that the command is too large and the robot will get `(0.6, 0.0, 0.0)`, and a speed of about 0.60 m/s.
5. Optional: watch the walk in a window: `python lessons/07-walking/walk.py --view`. On macOS run `mjpython` instead of `python`.
   Expected result: a window with G1 walking on the floor. Close the window to finish.
6. Open the notebook: `jupyter notebook lessons/07-walking/practice.ipynb`. Run cells 1–3 in order (Shift+Enter).
   Expected result: `SHOW_VIEWER = False`, no window opens, and it prints `Шаг физики, с: 0.002` (physics step, s) and a path end near `[5.04 0.53]`.
7. Run the "Команда и траектория" (command and trajectory) plot cell.
   Expected result: a top view with five lines: straight, two arcs in opposite directions, sideways walking and walking backward.
8. Run the "Насколько точно робот выполняет команду" (how accurately the robot follows the command) cell.
   Expected result: a table where commands of 0.2 / 0.4 / 0.6 m/s give 0.25 / 0.44 / 0.63 m/s: the robot walks slightly faster than ordered.
9. Run the "Маршрут вслепую: квадрат 2 × 2 м" (blind route: a 2 × 2 m square) cell.
   Expected result: a plot where the robot's path nearly repeats the square, and a line `расстояние до старта, м: 0.04` (distance to the start, m).
10. Change `TURN_S` to 2.3, then to 3.0, and run the cell again.
    Expected result: the path leaves the square, and the final distance to the start is about 1.5 m and 1.1 m. A small turning error accumulates from corner to corner, and the robot does not see it. This is why in the assignment you close the feedback loop.

## Assignment: lead G1 along a route

It checks the outcomes "Write a function that turns the robot's position and a target into a velocity command" and "Lead G1 along a route…". Takes ≈ 75 min.

Why: this is how any navigation works. One layer decides where to go and issues velocity commands, and another layer (the ready-made policy) moves the legs. The program you write is also needed for the final project.

Starter file: `lessons/07-walking/assignment.py`. Complete two functions in it.

1. `command_for(pose, target)` receives the robot's position `pose = (x, y, heading)` and the target `target = (x, y)`, and returns a command `(vx, vy, wz)`. The idea: compute the direction to the target, compare it with the heading, and turn in proportion to the heading error. When the robot faces the target, walk forward. When the target is far to the side or behind, first turn in place.
2. `walk_route(walker, waypoints, tolerance=0.3, timeout=60.0)` leads the robot through the route points in order: in a loop it reads `walker.pose()`, computes a command with `command_for` and calls `walker.step(cmd)`. A point counts as reached when the pelvis is closer to it than `tolerance` meters. The function returns the number of reached points and stops if the robot fell, `timeout` seconds of simulation (`walker.time`) have passed, or the route is complete.

Example for self-checking: the square `[(2, 0), (2, 2), (0, 2), (0, 0)]`. The reference solution completes it in 19 s of simulation. Position here means the coordinates of the pelvis on the floor in meters; the start is at (0, 0), and heading 0 points along the `x` axis.

Check your solution with your own command: `python tools/grade.py 7 lessons/07-walking/assignment.py`. The test checks more than the example: it uses other routes (a clockwise square, a zigzag, a point behind the start). A solution fitted to the example will not pass.

Hand in: the file `assignment.py` and the full output of `tools/grade.py`.

Grading criteria (the assignment is worth 7 points in the [grading scheme](../grading.md)). The test `tests/lessons/test_lesson07.py` checks it: point tolerance 0.3 m, a limit of 60 s of simulation per route.

| What we check | Full score | Partial score |
|---|---|---|
| `command_for`: turn sign, shortest way round, walking straight, not walking away from the target (tests `test_command_*`) | 3: all four tests pass | 1: only `test_command_turns_toward_target` passes |
| `walk_route` leads the robot along the "clockwise square" route (test `test_route_is_walked`) | 1: all points reached, the robot did not fall, within 60 s | 0 |
| The same for the "zigzag" route | 1 | 0 |
| The same for the "point behind the start" route | 1 | 0 |
| `walk_route` stops on `timeout` (`test_timeout_is_respected`) | 1: passes | 0 |

??? note "Hint: the robot spins in place or circles around the target"

    Check the sign of `wz`: a target on the left means a counterclockwise turn, so `wz` is positive. Another cause: you walk forward while the target is far to the side. While the heading error is larger than about 0.6 rad (35°), set `vx = 0` and only turn.

??? note "Hint: the target is behind, and the robot turns for a long time or the wrong way"

    Bring the heading difference into the range from −π to π, for example `math.atan2(math.sin(e), math.cos(e))`. Otherwise, with heading 3 rad and a target at −3 rad, the error is −6 rad and the robot takes the long way round.

??? note "Hint: the robot falls on turns or near the target"

    The command changes too abruptly. Do not ask for more than 0.6 m/s or a turn faster than 0.8 rad/s (`Walker` clips them anyway). Near the target, reduce `vx` in proportion to the distance so you do not overshoot or brake with a jerk.

??? note "Hint: the test hangs or takes very long"

    `walk_route` has no time check. In the loop, check `walker.time >= timeout` and `walker.fallen`.

## Check yourself

1. What does the policy receive as input and what does it return?

    ??? note "Answer"

        Input: 47 numbers (gyroscope, direction of gravity, velocity command, leg joint angles and velocities, the previous action, gait phase). Output: 12 corrections to the leg joint angles, from which the PD controller makes torques.

2. Where does the policy come from, what is its license, and why does the pinned version matter?

    ??? note "Answer"

        From the `unitree_rl_gym` repository by Unitree, BSD 3-Clause license, commit `276801e…`. If you do not pin the version, the file in the repository may change, and the robot would walk differently for different students.

3. You ask for `vx = 0.4`, and the robot walks at 0.44 m/s. Why is this not a bug in your code?

    ??? note "Answer"

        The policy is a neural network and only roughly follows the command. So you cannot compute exactly where the robot will end up from the command alone, and you need feedback on position.

4. The robot is at (0, 0) with heading 0, and the target is at (0, 2). What is the sign of `wz`?

    ??? note "Answer"

        Positive: the target is on the left, so the turn is counterclockwise. The direction to the target is π/2 rad, and the heading error is +π/2.

5. Why does a "blind" route (by timing) not work, while `walk_route` does?

    ??? note "Answer"

        A small turning error accumulates from corner to corner, and the square does not close. `walk_route` looks at where the robot is every 0.02 s and corrects the command.

## Summary

- You run the ready-made G1 walking policy on a CPU and give it forward, sideways and turning commands.
- You know where the policy comes from, under what license and at what version.
- You can explain what the policy receives as input and what it returns.
- You write a function that turns a position and a target into a velocity command, and lead G1 along a route.
- You know that without position feedback the error accumulates, and you know how to close the loop.

Tell us how it went in the [feedback form](../feedback.md): where you got stuck matters most.

## Further reading

- [unitree_rl_gym](https://github.com/unitreerobotics/unitree_rl_gym): where the policy comes from, how it is trained and how it runs on a real G1.
- [MuJoCo Menagerie: unitree_g1](https://github.com/google-deepmind/mujoco_menagerie/tree/main/unitree_g1): the robot model.
