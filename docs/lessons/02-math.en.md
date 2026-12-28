# Lesson 2: maths for a robot

## Why this matters

You want G1's hand to touch a cube lying "30 cm in front of the robot, at table height". The camera reports the cube in its
own coordinate system. The robot's pelvis is rotated and is not at the world origin. The elbow is bent by 60°. Until you can
convert coordinates from one system to another and read the rotations MuJoCo uses to describe every link, every such task turns
into guessing signs.

This lesson has exactly as much maths as the next lessons need: vectors, coordinate systems, angles and quaternions. You don't
study matrix algebra or rotation theory. You get working techniques and check them on the G1 model.

## What you will learn

- Explain how the world coordinate system differs from a link's coordinate system.
- Find the position and orientation of any G1 link in `data.xpos` and `data.xquat`.
- Convert a point from a link's frame to the world frame and back.
- Build a quaternion from an axis and an angle and rotate a vector with it.
- Read a quaternion `(w, x, y, z)`: find the rotation angle and axis.
- Explain how a joint angle changes a link's orientation.

## Time

| Part | Time |
|---|---|
| Material | ≈ 40 min |
| Practice | ≈ 60 min |
| Assignment | ≈ 90 min |
| Check yourself | ≈ 20 min |
| Total | ≈ 3.5 h |

The [syllabus](../syllabus.md) allows 4 h for this lesson: half an hour is spare. We will refine the real time after the pilot group.

## Vectors and coordinate systems

Start with an example. In the G1 model the pelvis (`pelvis`) stands at the point `(0, 0, 0.79)`: numbers in metres, in the
order `x`, `y`, `z`. Three numbers with a length and a direction are a **vector**. The length of `(x, y, z)` is
`√(x² + y² + z²)`. The difference of two points is a vector from one to the other, and the distance between the points is the
length of that vector.

But "(0, 0, 0.79)" means something only together with the question "relative to what?". The answer is a **coordinate system**:
an origin and three axes. MuJoCo has two kinds.

- The **world frame** is one for the whole scene. Its origin is on the floor, the `z` axis points up, and gravity acts along
  `-z` (in the model it is `(0, 0, -9.81)` m/s²).
- The **local frame of a link** (`body`) belongs to each link. Its origin is at the link's attachment point, and its axes
  rotate with the link. When the elbow bends, the forearm's frame moves and turns together with the hand.

The point `(0.1, 0, 0)` in the hand frame is "10 cm forward along the hand's `x` axis". In the world frame it has other
coordinates, and they change when the robot moves its arm. You need to compute both.

## Position and orientation of a link

The state of a link in the world frame is two things:

- **position**: a vector of three numbers, where the origin of the link's frame is;
- **orientation**: a rotation, where the axes of the link's frame point.

MuJoCo computes them when you call `mujoco.mj_forward(model, data)` and stores them in `data`:

| Array | Contents | Shape |
|---|---|---|
| `data.xpos[i]` | position of link `i` in the world frame, m | 3 numbers |
| `data.xquat[i]` | orientation of link `i`, quaternion `(w, x, y, z)` | 4 numbers |
| `data.xmat[i]` | the same orientation as a 3×3 matrix stored as 9 numbers | 9 numbers |

Get the index `i` by name: `mujoco.mj_name2id(model, mujoco.mjtObj.mjOBJ_BODY, "pelvis")`. Without `mj_forward`
the arrays hold old values; this is a common mistake.

## Angles and rotations

Joint angles in `data.qpos` and all angles in MuJoCo are measured in **radians**: `180° = π ≈ 3.1416 rad`,
`90° ≈ 1.5708 rad`. Conversion: `np.radians(degrees)` and `np.degrees(radians)`. G1's joint ranges in `model.jnt_range` are
in radians too: the left elbow, for example, goes from `-1.0472` to `2.0944` rad, that is from −60° to 120°.

The sign of an angle follows the right-hand rule: thumb along the joint axis, the other fingers show the positive direction.

You need two kinds of rotations: around one axis, and a sequence of them. Rotations in space don't obey the school rule
"swapping the terms doesn't change the sum". Example: take the vector `(0, 1, 0)`.

- Rotate by 90° about `x`, then by 90° about `z`: you get `(0, 0, 1)`.
- Rotate by 90° about `z`, then by 90° about `x`: you get `(-1, 0, 0)`.

So the order of rotations always matters.

## Rotation matrix

A rotation is written as a 3×3 matrix. It has three properties you will use:

- the columns of the matrix are the axes of the rotated frame, written in the world frame;
- to rotate a vector, multiply it by the matrix: `R @ v`;
- the inverse rotation is the transposed matrix `R.T`, not a complicated computation.

These give the conversion formulas. Let a link have position `p` and orientation matrix `R`:

```text
world point = p + R @ local point
local point = R.T @ (world point − p)
```

The first formula rotates the point and then shifts it. The second does it in the reverse order.

## Quaternion

MuJoCo stores a rotation not only as a matrix but as a **quaternion**: four numbers `(w, x, y, z)`. It is shorter than a
matrix, doesn't accumulate rounding errors, and is easy to build from an axis and an angle.

A rotation by angle `θ` about an axis `n` (a vector of length 1) is:

```text
q = (cos(θ/2), sin(θ/2)·nx, sin(θ/2)·ny, sin(θ/2)·nz)
```

Example: a 90° rotation about the `z` axis is `(0.7071, 0, 0, 0.7071)`, because `cos 45° = sin 45° ≈ 0.7071`.

What to remember:

- **The order is `(w, x, y, z)`**: `w` comes first. SciPy and ROS use `(x, y, z, w)`. If you mix them up, the rotation is
  wrong and nothing reports an error.
- A rotation quaternion has length 1. "No rotation" is `(1, 0, 0, 0)`.
- Angle from a quaternion: `θ = 2·arccos(w)`. The axis points along `(x, y, z)`.
- Quaternions `q` and `−q` describe the same rotation.
- Rotating a vector `v` by a quaternion `q = (w, u)`, where `u = (x, y, z)`:
  `v' = v + 2w·(u × v) + 2·u × (u × v)`. The sign `×` is the cross product, `np.cross`.
- The combined rotation "first `b`, then `a`" is the product `a·b` (in MuJoCo, `mujoco.mju_mulQuat`). The order matters again.

MuJoCo has ready functions: `mju_rotVecQuat` rotates a vector, `mju_axisAngle2Quat` builds a quaternion from an axis and an
angle, `mju_mulQuat` multiplies quaternions, `mju_negQuat` gives the inverse rotation.

## Practice

!!! warning "mj_forward first"

    Link positions in `data` are updated only after `mujoco.mj_forward`. If you changed `data.qpos` and didn't call it,
    `xpos` and `xquat` still show the old pose.

!!! note "You need the G1 model"

    The notebook loads G1 through `g1course.model.load_model`. If the model is missing, run
    `python lessons/00-setup/fetch_model.py` (lesson 0). The model comes from MuJoCo Menagerie at commit
    `0b8773ab17a2472e819ac366cd9f73d4df352435`.

Takes ≈ 60 min. Open the notebook `lessons/02-math/practice.ipynb` (`jupyter lab` or `jupyter notebook` from the repository
root). Run the cells from top to bottom; the whole notebook runs in a few seconds on a laptop without a graphics card.

1. Run the first cell: it loads G1 and puts it in the "standing" pose.
   What you should get: the line `Звеньев в модели: 31` (the notebook prints in Russian: "31 bodies in the model").
2. Run section 1 and read `xpos` and `xquat` of `pelvis`, the left elbow and the left hand.
   What you should get: for `pelvis`, `xpos=[0. 0. 0.79]` and `xquat=[1. 0. 0. 0.]`, so the pelvis is at `(0, 0, 0.79)` m and
   not rotated. For `left_wrist_yaw_link` the position is close to `[-0.017 0.2218 0.7209]`.
3. Run section 2: the `xmat` matrix and the hand axes.
   What you should get: three axis vectors and an identity matrix in `R @ R.T`, so the hand axes are perpendicular and have length 1.
4. Run section 3: the point `(0.1, 0, 0)` in the hand frame is converted to the world frame in three ways.
   What you should get: `совпадают: True` ("match: True"), and a world point close to `[-0.0078 0.2419 0.6234]`.
5. Run section 4: the reverse conversion and the hand position in the pelvis frame.
   What you should get: `вернулись в систему кисти: [0.1 0. 0.]` ("back in the hand frame") and
   `начало кисти в системе таза: [-0.017 0.2218 -0.0691]` ("hand origin in the pelvis frame"): the hand is 22 cm to the left and 7 cm below the pelvis.
6. Run section 5: the left elbow bends by 0, 0.5 and 1 rad.
   What you should get: three lines where the hand's `xpos` and `xquat` differ. Write down how the hand's height `z` changed (it falls from ≈ 0.86 to ≈ 0.73 m).
7. Run section 6: the hand's quaternion is split into angle and axis.
   What you should get: a rotation of about `69.5°`, a quaternion length of `1.0000`, and the rebuilt quaternion equals the original.
8. In the section 5 cell, replace the joint `left_elbow_joint` with `left_shoulder_pitch_joint` and the value 0.5 with any value
   in `model.jnt_range`, then rerun cells 5–6.
   What you should get: the hand's position and quaternion changed, the quaternion length is still 1.

To watch the robot in a window, set `SHOW_VIEWER = True` in the notebook. It is off by default so that the notebook can run
without a user interface.

## Assignment: maths on G1

The assignment tests the points "Convert a point from a link's frame to the world frame and back" and "Build a quaternion
from an axis and an angle and rotate a vector with it".

Why: converting coordinates between frames is needed in every arm-control task. If you write it yourself and check it against
MuJoCo, in lesson 4 you will know the mistake isn't here. Takes ≈ 90 min.

Hand in two things:

1. The file `lessons/02-math/assignment.py` with the functions written. You may not use `mujoco.mju_*` or SciPy in the solution:
   write the computation yourself. NumPy and reading data from `data` are allowed.
2. A table of seven numerical answers, three decimal places, in metres.

Check your functions before handing in: `python tools/grade.py 2 lessons/02-math/assignment.py`. The test checks more than the
examples in the text: it uses another link and other angles.

Get the answers by calling your functions:

| № | Question | Answer |
|---|---|---|
| 1 | Quaternion of a 90° rotation about the `y` axis | 4 numbers `(w, x, y, z)` |
| 2 | Where this rotation sends the vector `(1, 0, 0)` | 3 numbers |
| 3 | World coordinates of the point `(1, 0, 0)` in a frame with origin `(1, 2, 3)` rotated by 90° about `z` | 3 numbers |
| 4 | World coordinates of `right_ankle_pitch_link` when, in the "standing" pose, `right_knee_joint` = 1.2 rad | 3 numbers |
| 5 | Distance between the origins of `left_wrist_yaw_link` and `right_wrist_yaw_link` in the "standing" pose, m | 1 number |
| 6 | Origin of `left_wrist_yaw_link` in the `pelvis` frame when `left_elbow_joint` = 1 rad | 3 numbers |
| 7 | The point `(0.1, 0, 0)` from the `left_wrist_yaw_link` frame in the `pelvis` frame when `left_elbow_joint` = 1 rad | 3 numbers |

The "standing" pose is keyframe 0 of the model (`mujoco.mj_resetDataKeyframe(model, data, 0)`). Set an angle by writing to
`data.qpos[model.jnt_qposadr[joint_id]]`, then call `mujoco.mj_forward`.

Grading criteria (the assignment is worth 8 points in the [grading](../grading.md)):

| What we check | Full marks | Partial marks |
|---|---|---|
| Functions in `assignment.py` | 4: `python tools/grade.py 2 …` passes all 5 checks | 2: only the pure-maths checks pass (quaternion, rotation, point conversion) and the G1 functions don't; 0: the test doesn't run |
| Answers 1–3 (pure maths) | 2: all three correct within 0.001 | 1: two of three correct |
| Answers 4–7 (G1 model) | 2: all four correct within 0.001 | 1: three of four correct, or all four but in the wrong frame (world instead of local) |

The sample solution with answers is kept by the instructor and is not shown to students before grading.

??? note "Hint: answer 2 isn't what you expect"

    Check the quaternion order. In MuJoCo `w` comes first. For 90° about `y` you should get `(0.7071, 0, 0.7071, 0)`,
    and the `x` axis goes to `-z`.

??? note "Hint: answers 4–7 don't change when you change the angle"

    You didn't call `mujoco.mj_forward` after writing to `data.qpos`, or you wrote the angle to the wrong address: in G1 the joint
    index and the index of its angle in `qpos` differ, because `qpos` starts with 7 numbers for the free-floating base.

??? note "Hint: conversion to the local frame gives strange numbers"

    To go from the world to a link, first subtract the link's position, then rotate by the **inverse** rotation.
    For a quaternion the inverse rotation is `(w, −x, −y, −z)`.

## Check yourself

1. Which rotation is the quaternion `(0.7071, 0, 0, 0.7071)`?

    ??? note "Answer"

        An angle of `2·arccos(0.7071) = 90°` about the axis `(0, 0, 1)`, that is about `z`. The order is `(w, x, y, z)`: `w` is first.

2. The pelvis is at `(0, 0, 0.79)` and not rotated. What are the world coordinates of the point `(0.1, 0, 0)` in the pelvis frame?

    ??? note "Answer"

        `(0.1, 0, 0.79)`. There is no rotation (`R` is the identity), so just add the pelvis position.

3. You rotated the vector `(0, 1, 0)` by 90° about `z`, then by 90° about `x`. What did you get, and does the result change
   if you swap the rotations?

    ??? note "Answer"

        After the first rotation `(-1, 0, 0)`, and the second leaves it at `(-1, 0, 0)`. If you rotate about `x` first and then about `z`,
        you get `(0, 0, 1)`. The result changed: rotations in space don't commute.

4. You wrote a new elbow angle to `data.qpos`, but the hand's `data.xpos` didn't change. What did you forget?

    ??? note "Answer"

        The call `mujoco.mj_forward(model, data)`. Only it (or a simulation step) recomputes link positions.

5. Why must a quaternion have length 1, and how do you check it?

    ??? note "Answer"

        The rotation formulas are correct only for a unit quaternion: otherwise the vector is also stretched. Check:
        `np.linalg.norm(q)` must equal 1 up to rounding error.

6. What is the inverse of a rotation matrix `R`?

    ??? note "Answer"

        The transpose `R.T`. That is why you can go from the world to a link's frame as `R.T @ (point − position)`.

## Summary

- You tell the world frame from a link's frame and know where `data` holds a link's position and orientation.
- You convert a point from a link's frame to the world frame and back with `p + R @ v` and `R.T @ (w − p)`.
- You build a quaternion `(w, x, y, z)` from an axis and an angle and read its angle and axis.
- You know that the order of rotations matters and that MuJoCo angles are in radians.
- You checked your formulas on the G1 model with the `tools/grade.py` test.

Tell us how it went in the [feedback form](../feedback.md).

## Further reading

- [MuJoCo documentation: computation, frames and quaternions](https://mujoco.readthedocs.io/en/stable/computation/index.html)
- [MuJoCo API reference: `mju_*` functions](https://mujoco.readthedocs.io/en/stable/APIreference/APIfunctions.html)

Tell us how it went in the [lesson feedback](../feedback.md): especially where you got stuck.
