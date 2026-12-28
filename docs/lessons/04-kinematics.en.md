# Lesson 4: forward and inverse kinematics of the arm

## Why this matters

A robot has to pick up a glass. The camera knows where the glass is: 30 cm ahead, 20 cm to the left, 1 m above the floor.
But the only thing you can control is joint angles: shoulder, another shoulder joint, yet another, elbow. Which angles put
the hand exactly at that point? Guessing is hopeless: the G1 arm has four main joints and thousands of angle combinations.

In this lesson you solve the problem in both directions. First you compute where the hand ends up for given angles
(**forward kinematics**). Then the other way round: you find the angles that put the hand at a given point (**inverse
kinematics**). The poses from lesson 3 can now be given not by angles but by a point to reach for.

## What you will learn

- Compute the position of the G1 hand from the chain of joints and check it against MuJoCo data.
- Explain what the Jacobian shows and where `mj_jacBody` gets it from.
- Write one iteration of numerical inverse kinematics: error, Jacobian step, clipping to joint ranges.
- Bring the hand to a given point with 1 cm accuracy and verify it with the autograder.
- Tell from the final distance that a point is unreachable, and explain why.

## Time

| Part | Time |
|---|---|
| Material | ≈ 45 min |
| Practice | ≈ 100 min |
| Assignment | ≈ 120 min |
| Check yourself | ≈ 20 min |
| Total | ≈ 5 h |

This matches the estimate in the [course syllabus](../syllabus.md). We will refine the real time after a pilot group.

## Where the hand is: forward kinematics

An example first. You stretch your arm forward. The shoulder is 0.1 m to the side of the torso, the forearm is farther
still. If you raise the shoulder by 30°, the whole arm with the hand turns around the shoulder joint. The hand's position is
determined by a chain: each link sits relative to the previous one, and the joint between them rotates the next link.

A **link** (a `body` in MuJoCo) is a rigid part of the robot. A **link pose** is a point `p` in the world frame and a
rotation `R` (a 3×3 matrix, lesson 2). A link is attached to its parent at `body_pos` with rotation `body_quat`, and the joint
adds a rotation by the angle `q` around the axis `jnt_axis`. To get the hand position, walk from the torso to the hand and do
three things at each link:

```
p = p + R · body_pos          # moved to the origin of the link
R = R · R(body_quat)          # rotated with the link
R = R · R(axis, q)            # the joint itself rotated
```

That is forward kinematics. By "hand" in this lesson we mean the origin of the frame of the link `left_wrist_yaw_link`
(or `right_wrist_yaw_link`): a point at the wrist. The G1 model in `scene.xml` has no separate hand point, and MuJoCo computes link
positions itself: the array `data.xpos` after `mujoco.mj_forward(model, data)`. In the practice you will compare your
calculation with `data.xpos`: they agree to about 10⁻¹⁶ m.

The G1 arm has seven joints: `shoulder_pitch`, `shoulder_roll`, `shoulder_yaw`, `elbow`, `wrist_roll`, `wrist_pitch` and
`wrist_yaw`, with the prefix `left_` or `right_` and the suffix `_joint`. Take angle ranges from the model, for example
`model.joint("left_elbow_joint").range`.

## The Jacobian: how an angle moves the hand

An example: the elbow turned by 0.01 rad. The hand moved by about 0.184 m · 0.01 = 1.8 mm. Each joint has its own
coefficient, and it depends on the pose. The **Jacobian** `J` is a table of these coefficients: rows are the x, y, z axes of the
hand, columns are joints. For small angle changes `Δq` the hand displacement is

```
Δp ≈ J · Δq
```

MuJoCo computes the Jacobian with `mujoco.mj_jacBody(model, data, jacp, jacr, body_id)`. The array `jacp` of size
(3, `model.nv`) receives the position Jacobian. Its columns are numbered by **degree-of-freedom addresses** `model.jnt_dofadr`
(like `qfrc_applied` in lesson 3), not by addresses in `qpos`. Pick the columns you need with `jacp[:, arm_joint_dofadrs]`.

## Inverse kinematics by iteration

Now the other way. The target point is `target`, the hand is now at `p`. The **error** is `e = target − p`. If `Δp = J · Δq` held
exactly, we would solve `J · Δq = e`. But `J` is a 3×4 or 3×7 matrix, not a square one. We take a **damped least squares** step:

```
Δq = Jᵀ · (J · Jᵀ + λ² · I)⁻¹ · e
```

Here `λ` (damping, use 0.05) keeps the step from blowing up near singular poses, where the arm is stretched and some directions
are unavailable. The Jacobian is valid only for small steps, so we repeat:

1. `mj_forward`, compute the error `e`. If `|e|` is below the tolerance `tol`, stop.
2. Compute `J` and the step `Δq`. Limit each component of the step to 0.3 rad.
3. Add `Δq` to the angles and **clip** the angles to the joint ranges `model.jnt_range` (`np.clip`).
4. Go back to step 1, at most `max_iter` times.

!!! note "Why not an exact formula"

    Inverse kinematics has no single answer: for an arm with four joints and a point in space (3 numbers) there are infinitely
    many solutions, and for some points there are none. The numerical method finds one solution near the starting pose.

If the point is unreachable (farther than the outstretched arm), the method honestly runs into the joint limits, and the final
distance stays large. That is the sign of unreachability: check "the hand was brought there" by the distance, not by the fact
that the code finished.

## Practice

Takes ≈ 100 min. Notebook: `lessons/04-kinematics/practice.en.ipynb`. You need the G1 model from lesson 0.

!!! warning "Run from the repository root and inside the `.venv` environment"

    The notebook and the tests take the model from the path set in lesson 0. If `third_party/mujoco_menagerie` is missing, run `python lessons/00-setup/fetch_model.py`.

1. Open the notebook: `jupyter notebook lessons/04-kinematics/practice.en.ipynb`.
   What you should get: the notebook "Lesson 4…" opens in the browser.
2. Run the first two cells (Shift+Enter): imports and the `hand_by_hand` function.
   What you should get: `arm joints: 7 | hand link: left_wrist_yaw_link` is printed, no window opens (`SHOW_VIEWER = False`).
3. Run the "Comparing with MuJoCo" cell.
   What you should get: a table of five poses; in each, "by hand" and "MuJoCo" match, the difference is below 10⁻¹⁰ m, and the "largest difference" line shows the same number.
4. Run the Jacobian cell.
   What you should get: for four joints, the Jacobian column from MuJoCo matches the numerical estimate (for the elbow, `[-0.01 0. -0.184]`).
5. Run the inverse kinematics and plot cells.
   What you should get: `iterations: 4`, final distance about 0.004 m (below the 0.005 m tolerance), a falling curve below the dashed tolerance line.
6. Run the "Your own points" cell, then add the point `[0.3, 0.1, 1.0]` to the list and run it again.
   What you should get: for the first two points the final distance is below 0.005 m; for `[1.0, 0.2, 1.05]` there are 500 iterations and a distance of about 0.63 m: the point is unreachable. For your own point, decide yourself whether it was reached and from which number you can tell.
7. Optional: set `SHOW_VIEWER = True` and run the last cell.
   What you should get: a window with G1, the left arm reaching for the point. On macOS run through `mjpython` instead of `python`.

## Assignment: bring the hand to a point

Covers the items "Write one iteration of numerical inverse kinematics…" and "Bring the hand to a given point with 1 cm accuracy…". Takes ≈ 120 min.

Why: this is how you tell a robot where to reach, instead of which angles to set. You will need the function in lessons 5 and 6 and in the final project.

Starter file: `lessons/04-kinematics/assignment.py`. Complete two functions in it.

1. `hand_position(model, data, body)` returns the position of the link `body` in the world frame (an array of 3 numbers, m) after `mj_forward`.
2. `solve_ik(model, data, target, joints, body, tol=0.005, max_iter=500)` brings the link `body` to the point `target` (m), changing only the angles of the joints in the list `joints` in `data.qpos`. It returns the distance from the link to the point at the end (m). The angles stay within the joint ranges. An unknown joint or link name raises `KeyError`.

Example for self-checking: left arm, `joints = ["left_shoulder_pitch_joint", "left_shoulder_roll_joint", "left_shoulder_yaw_joint", "left_elbow_joint"]`, `body = "left_wrist_yaw_link"`, `target = [0.3, 0.2, 1.05]`.

Check your solution with your own command: `python tools/grade.py 4 lessons/04-kinematics/assignment.py`. The test uses other cases: the right arm, seven joints, a point built from other angles, an unreachable point. A solution tuned to the example will not pass.

Submit: the `assignment.py` file and the full output of `tools/grade.py`.

Grading criteria (the assignment is worth 12 points under [grading](../grading.md)). The test `tests/lessons/test_lesson04.py` checks: hand position tolerance 0.01 m (1 cm), `tol = 0.005 m`, angles inside the joint ranges.

| What we check | Full score | Partial score |
|---|---|---|
| `hand_position` matches `data.xpos` after an angle change (`test_hand_position_matches_mujoco`) | 2: passes | 0 |
| `solve_ik` brings the hand to a reachable point (4 cases in `test_solve_ik_reaches_reachable_target`, two of them near joint limits) | 6: 1.5 per case | 0 |
| Only the joints in `joints` change (`test_other_joints_do_not_move`) | 2: passes | 0 |
| An unreachable point gives a large distance and angles in range (`test_unreachable_target_is_reported_by_distance`) | 1: passes | 0 |
| An unknown joint raises `KeyError` (`test_unknown_joint_is_reported`) | 1: passes | 0 |

??? note "Hint: the test fails with `NotImplementedError`"

    You did not replace `raise NotImplementedError(...)` with your code. Start with `hand_position`: you need `mj_forward` and a row of `data.xpos`.

??? note "Hint: the hand moves away from the point or the angles became `nan`"

    Check the sign of the error: `e = target − p`, not the other way round. If the step is too large, add the damping `λ = 0.05` and limit the step to 0.3 rad.

??? note "Hint: the Jacobian has the wrong size or the wrong joints move"

    The columns of `jacp` are numbered by `model.jnt_dofadr`, and the angles in `data.qpos` by `model.jnt_qposadr`. These are different arrays; do not mix them up.

## Check yourself

1. What does the Jacobian column for the elbow show?

    ??? note "Answer"

        How the hand moves (in x, y, z) for a small change of the elbow angle by 1 rad, with the other angles as they are now. For a small `Δq` the displacement is `J · Δq`.

2. Why is inverse kinematics solved by iteration rather than in one step?

    ??? note "Answer"

        The Jacobian is valid only near the current pose: after a move the arm is in another pose and the coefficients change. So the step is repeated until the error is below the tolerance.

3. Why does the step contain the term `λ² · I`?

    ??? note "Answer"

        Near singular poses (for example, a stretched arm) the matrix `J · Jᵀ` is almost degenerate and the step becomes huge. Damping bounds it at the cost of slightly slower convergence.

4. `solve_ik` finished without errors. Is that enough to say the hand is at the point?

    ??? note "Answer"

        No. For an unreachable point the function also finishes, but with a large final distance. Check the result by the returned distance (or by `data.xpos`) and compare it with the tolerance.

5. Your manual hand position differs from `data.xpos` by 0.3 m. What do you check first?

    ??? note "Answer"

        The order of transformations: first move by `body_pos`, then rotate by `body_quat`, then by the joint angle. Also whether `mj_forward` was called before reading `data.xpos`.

## Summary

- You compute the hand position from the chain of joints and check it against MuJoCo.
- You explain that the Jacobian links small angle changes to hand displacement.
- You write numerical inverse kinematics: error, a damped Jacobian step, clipping angles to ranges.
- You bring the hand to a point with 1 cm accuracy and verify the solution with the autograder.
- You recognise an unreachable point by the large final distance.

Tell us how it went in the [feedback form](../feedback.md): where you got stuck matters most.
