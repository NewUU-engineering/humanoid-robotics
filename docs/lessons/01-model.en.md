# Lesson 1: what a robot model is made of

## Why this matters

You want G1 to raise its arm. You write an angle of 3 radians in your program, and the shoulder stops earlier: the
joint has a limit. Or you send the knee a signal of 1 and expect a torque of 1 N·m, but the knee goes to an angle of
1 rad, because the actuator takes an angle, not a torque. All of this is written in the model file. Whoever can read
it does not guess why the robot ignores commands but finds the answer in a minute.

In lesson 0 you saw that G1 has 30 joints and 29 actuators and guessed why the numbers differ. Now you will learn the
exact answer and how to get any model data through the MuJoCo API.

## What you will learn

- Find the body, joint and actuator tags in an MJCF file and explain how they are connected.
- Print the list of joints with their angle ranges in radians and degrees through the MuJoCo API.
- Print the list of actuators and tell from `gainprm` and `biasprm` whether they control torque or position.
- Explain why there are 30 joints but 29 actuators.
- Build a table of the joints of one leg or arm with ranges, actuators and torque limits.

## Time

| Part | Time |
|---|---|
| Material | ≈ 30 min |
| Practice | ≈ 50 min |
| Assignment | ≈ 60 min |
| Check yourself | ≈ 10 min |
| Total | ≈ 2.5 h |

The [syllabus](../syllabus.md) allows 3 h for this lesson, leaving a margin for reading the model file. We will refine the
real time after a pilot group.

## A model is a tree

Imagine describing an arm over the phone. You say: "The shoulder attaches to the torso and rotates around a horizontal
axis. The forearm attaches to the shoulder and bends at the elbow by no more than 120°." You named the **bodies**
(shoulder, forearm), the **joints** (where and around what they rotate) and the **limits** (how far). MJCF is the same
kind of description written in XML, which MuJoCo reads.

Here is a piece of the real G1 file, the left knee (`g1.xml` from MuJoCo Menagerie):

```xml
<body name="left_knee_link" pos="-0.078273 0.0021489 -0.17734" quat="0.996179 0 0.0873386 0">
  <joint name="left_knee_joint" axis="0 1 0" range="-0.087267 2.8798"/>
  ...
</body>
```

Three things can be seen in it.

- A **body** (`body`) is a rigid part of the robot. Bodies are nested: the knee sits inside its parent, the thigh, so
  it moves along with it. This gives a tree from `world` through `pelvis` to the hands and feet. The model has 31
  bodies, counting `world`.
- A **joint** (`joint`) says how a body may move relative to its parent. `axis` is the rotation axis, `range` is the
  angle limit. The units in this file are radians (`angle="radian"` at the top): 2.88 rad is 165°.
- The position of a body in its parent (`pos`, `quat`) shows where the part is attached. Rotations and quaternions are
  covered in lesson 2.

One special joint is `floating_base_joint` of type `free`. It is not a motor: it describes where the pelvis is in space
(3 coordinates and a rotation). It has no limit and no actuator. That is why there are 30 joints but 29 actuators.

## An actuator is what you control

A joint describes how the body *can* move. It is moved by an **actuator** (`actuator`), a model of a motor. You send
the actuator a number `ctrl`, and what it means depends on the type:

- **Torque.** `ctrl` is the turning force in N·m. Such an actuator has `gainprm[0] = 1` and `biasprm` of zeros.
- **Position.** `ctrl` is the target angle. MuJoCo computes the torque itself: `kp·(ctrl − angle) − kv·velocity`.
  Such an actuator has `gainprm[0] = kp` and `biasprm = [0, −kp, −kv]`.

In the G1 file all actuators are written with the tag `<position class="g1" ... forcerange="-88 88"/>`: they are
position actuators, and `kp = 500` is set once in `<default class="g1">`. `forcerange` differs per actuator: ±88,
±139, ±50, ±25 or ±5 N·m (the knee and `hip_roll` have ±139). It limits the resulting torque. The Menagerie README
lists among the modelling steps "Added joint position actuators (needs tuning)", so the actuators need tuning: in
lesson 3 you will write your own controller on top of them.

!!! note "Where the model comes from and its license"

    The `unitree_g1` model comes from [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie); its
    source is the G1 description by Unitree Robotics. The model license is BSD-3-Clause (the `LICENSE` file next to
    the model). We do not copy the model into the course: the `fetch_model.py` script downloads it at a pinned commit.

## Practice

!!! warning "Download the model first"

    If `python lessons/00-setup/check_env.py` does not print `Окружение готово.`, go back to [lesson 0](00-setup.md).
    Without the model the notebook fails in the first cell.

Takes ≈ 50 min. Run all commands from the repository root with the `.venv` environment active.

1. Open the model file in a text editor: `third_party/mujoco_menagerie/unitree_g1/g1.xml`.
   What you should get: you see `<compiler angle="radian" .../>` at the top and the `<actuator>` block near the end.
2. Find the tag `<body name="left_knee_link"` and inside it `<joint name="left_knee_joint"`. Write down `range`.
   What you should get: `-0.087267 2.8798`.
3. In the `<actuator>` block find the line with `left_knee_joint` and write down `forcerange`.
   What you should get: `-139 139`.
4. Start Jupyter: `python -m jupyter notebook lessons/01-model/practice.ipynb`. Leave the cell with
   `SHOW_VIEWER = False` as it is.
   What you should get: the notebook is open and the first cell holds the imports.
5. Run the cells up to the section "1. Тела" in order (Shift+Enter).
   What you should get: `Тел (nbody): 31`, `Суставов (njnt): 30`, `Приводов (nu): 29`, `nq: 36`, `nv: 35`.
6. Run section "2. Суставы". Find the left knee row in the table and compare it with step 2.
   What you should get: the knee range `-0.087 … 2.880` rad, which is `-5.0 … 165.0` degrees. For
   `floating_base_joint` the range column shows "без предела" (no limit).
7. Run sections "3. Приводы" and "4. Какой сустав двигает какой привод".
   What you should get: every actuator has `kp` of 500, the knee torque is ±139 N·m, and the list "Суставы без привода"
   holds one name: `floating_base_joint`. Actuator types: `{'позиция'}` (position).
8. Run section "5. Таблица суставов по префиксу" and replace the prefix `"left_hip"` with `"left_ankle"`.
   What you should get: two rows, `left_ankle_pitch_joint` with range `-0.87 … 0.52` and `left_ankle_roll_joint`
   with range `-0.26 … 0.26`. The notebook does not build a table for a whole limb: that is the assignment.
9. Run section "6. Поза по умолчанию".
   What you should get: the left knee angle is `0.0` and lies within the range. No viewer window opens.

The notebook's printed labels are in Russian; the numbers are what matters.

## Assignment: a joint table of one limb

It checks the outcomes "Print the list of actuators…" and "Build a table of the joints of one leg or arm…". Why: you
build a passport of the limb that you will use in lessons 3 and 4: which angles are allowed and how much torque can be
applied. Takes ≈ 60 min.

Choose the **right leg** (6 joints: hip pitch/roll/yaw, knee, ankle pitch/roll) or the **left arm** (7 joints:
shoulder pitch/roll/yaw, elbow, wrist roll/pitch/yaw). The left leg is solved in the reference solution, so you cannot
take it.

Submit:

1. A file `table.md` with a table, one row per joint. Columns: `joint | min, rad | max, rad | actuator | torque limit, N·m`.
   Take names from the model, angles in radians with two decimals, torque as an integer. Example row:
   `| left_hip_pitch_joint | -2.53 | 2.88 | left_hip_pitch_joint | 88 |`.
2. Two or three lines of answer under the table: which joint of your limb has the narrowest range in degrees, and what
   type its actuators are (torque or position), with a reason.

Check the table before submitting with `python tools/grade.py 1 table.md` (the script is in the repository, folder `tools/`).
What you should get: `passed` at the end (`skipped` means the model is not downloaded: run `python lessons/00-setup/fetch_model.py` first). If the test fails, it says which row is wrong.

## Reference solution

The reference lives with the teacher, in the private samples repository, folder `lesson01/`: it is not published on the site or given to students.
It covers the left leg and answers for the right leg and the left arm. Assignments are checked with
`tools/grade.py 1`, which compares the table with the reference by default.

## Grading criteria

The assignment is worth 8 points per [grading](../grading.md); the split inside the assignment was approved by the
course author.

| What we check | Full score | Partial score |
|---|---|---|
| All joints of the limb | 2: all rows present, names as in the model | 1: one joint missing; 0: more missing |
| Ranges | 3: all ranges correct (tolerance 0.01 rad), `grade.py` has no complaints | 2: at least two thirds of rows correct; 1: at least a third; 0: fewer |
| Actuators and torque limits | 1: actuator name and torque correct in every row | 0: there are errors |
| Answer under the table | 2: the right joint is named and the type "position" is justified by `gainprm`/`biasprm` | 1: one of the two is right; 0: no answer |

Two reviewers reach the same result: the table is checked by `tools/grade.py`, the answer is compared with the reference.

??? note "Common mistakes: positive and negative ranges are mixed up"

    On the right side some range signs are mirrored relative to the left. For example, `hip_roll`. Do not copy rows
    from the left side: take the `limb_table` function from the notebook and call it with the prefix of your side,
    for example `"right_"`. Do not include extra joints (the arms, if you chose a leg).

??? note "Common mistakes: the actuator is not found by name"

    In G1 the actuator and joint names match, but the reliable link is `model.actuator_trnid`. Look for the actuator
    that refers to your joint, as in section 4 of the notebook.

??? note "Common mistakes: degrees instead of radians"

    `grade.py` expects radians. If your numbers look like 165, you wrote degrees: convert with `np.radians(...)` or
    copy the values from the "rad" columns.

## Check yourself

1. How does a joint differ from an actuator?

    ??? note "Answer"

        A joint describes how a body can move (axis and limit). An actuator is the motor you control. The joint
        `floating_base_joint` has no actuator.

2. Why does G1 have 30 joints and 29 actuators?

    ??? note "Answer"

        One joint, `floating_base_joint`, is of type `free`. It sets the pelvis position in the world and has no
        motor. The other 29 joints have one actuator each.

3. You send `ctrl = 0.5` to the knee actuator. Is it a torque of 0.5 N·m or an angle?

    ??? note "Answer"

        An angle of 0.5 rad, because the actuator is a position one: `gainprm[0] = 500`, `biasprm = [0, −500, −kv]`.
        The torque is `kp·(0.5 − angle) − kv·velocity`, clipped to ±139 N·m.

4. A document gives a joint angle as 2.88. How do you check whether it is radians or degrees?

    ??? note "Answer"

        Look at `<compiler angle="..."/>` at the top of the MJCF. In the G1 file it is `radian`, so 2.88 rad ≈ 165°.

## Summary

- The G1 model is a tree of bodies: bodies are linked by joints, angle limits are in `range`.
- Through the MuJoCo API you get joint names and ranges and actuator parameters.
- G1 actuators are position ones: `ctrl` is an angle, not a torque.
- There is one more joint than actuators because of the free joint of the pelvis.
- You can build a limb passport: joints, ranges, actuators, torque limits.

Tell us how it went in the [feedback form](../feedback.md).
