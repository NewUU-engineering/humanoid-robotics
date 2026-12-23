# Lesson 6: center of mass and balance

## Why this matters

You raise both of G1's arms forward, as if it were carrying a tray, and let go of its torso. A second and a half later the
robot is face down on the floor. In lesson 3 this never happened: a harness held the torso, so there was nowhere to fall.
A real robot has no harness, so before any arm or leg movement you have to answer one question: will it fall?

A simple picture answers it, a view from above: where the feet are, and where the center of mass "points". You will learn
to compute the center of mass, draw the support area, and find a pose in which G1 stands on its own. You need this in
lesson 7: walking is controlled falling, and it cannot be explained without the center of mass.

## What you will learn

- Find G1's center of mass as the mass-weighted average of the body positions.
- Draw the support area of the feet and mark the projection of the center of mass on it.
- Explain why the robot stands or falls from the position of the center-of-mass projection relative to the support area.
- Find the cause of a fall when the center-of-mass projection lies inside the support area.
- Find a pose in which G1 stands for 5 s with its torso unpinned.

## Time

| Part | Time |
|---|---|
| Material | ≈ 40 min |
| Practice | ≈ 90 min |
| Assignment | ≈ 90 min |
| Check yourself | ≈ 20 min |
| Total | ≈ 4 h |

This matches the estimate in the [course syllabus](../syllabus.md). We will refine the real time after a pilot group.

## Center of mass

Start with an example. Balance a ruler on your finger. It stays up if your finger is under the middle and falls if you slide
the finger to the end. The point where the ruler balances is its center of mass. For a ruler it is in the middle, because
it is the same along its length. A robot has uneven mass: a heavy pelvis and torso, light hands.

Now the definition. The **center of mass** is the average of the positions of all body parts, where heavy parts count more
than light ones. If body `i` has mass `mᵢ` and its own center of mass is at `rᵢ`, then the center of mass of the whole
robot is:

```
r = (m₁·r₁ + m₂·r₂ + … ) / (m₁ + m₂ + … )
```

In MuJoCo the mass of a body is `model.body_mass[i]`, and the position of its own center of mass in the world frame
(lesson 2) is `data.xipos[i]`. Body 0 is the world, so leave its mass out. For the whole robot MuJoCo gives a ready value
in `data.subtree_com[1]`: the center of mass of the pelvis and everything attached to it. You compute it yourself to see
what is behind the number, then compare it with MuJoCo.

In the `stand` keyframe of the G1 model the robot weighs about 33.3 kg and its center of mass is at a height of about 0.69 m,
almost exactly above the pelvis: `x ≈ 0.003 m`, `y ≈ 0 m`. The `x` axis points forward, `y` to the left, `z` up.

## Support area

Look at the robot from above. Each foot touches the floor at four points: in the model they are four small spheres on the
sole. The **support area** is the smallest convex polygon that contains all the contact points of both feet. Convex means
no dents: if you take two points inside, the segment between them is inside too. The floor between the feet counts as well:
the area covers the feet and the gap between them.

In the standing pose the G1 support area is a rectangle: from −0.05 to 0.12 m along `x` and from −0.149 to 0.149 m along `y`
(numbers from the Menagerie model at the pinned commit; the spheres have a 5 mm radius).

The **center-of-mass projection** is the point `(x, y)` of the center of mass seen from above, that is, without the height `z`.

## Why the robot stands or falls

The rule for a robot at rest: if the center-of-mass projection lies inside the support area, gravity and the floor reaction
balance, and the robot can stand. If the projection leaves the support area, the floor cannot "hold" it up: the robot starts
rotating about the edge of the support area, which means it falls.

This is a necessary condition, not a guarantee. In the lesson you will see it yourself: with the arms raised forward, G1's
center-of-mass projection moves only 4 cm forward and stays 7 cm from the edge of the support area, yet the robot still
falls. The reason is the actuators: they are position actuators with finite stiffness, 500 N·m/rad. Under load the legs sag
a little, the torso tilts, the center of mass moves further, and the load grows even more. We checked: if you double the
actuator stiffness in a copy of the model, the same pose stands. A reliable rule of thumb: keep the center-of-mass
projection near the middle of the support area, not just "somewhere inside".

!!! note "Where these numbers come from"

    They were obtained on the Menagerie model at commit `0b8773ab17a2472e819ac366cd9f73d4df352435` and MuJoCo 4.2.0. On
    another version the figures may differ a little, but the picture stays the same.

## Practice

Takes ≈ 90 min. Notebook: `lessons/06-balance/practice.en.ipynb` (the Russian one is `practice.ipynb`). You need the G1 model from lesson 0.

!!! warning "Run from the repository root, in the `.venv` environment"

    The notebook loads the model from the path set in lesson 0. If `third_party/mujoco_menagerie` is missing, run
    `python lessons/00-setup/fetch_model.py`.

1. Open the notebook: `jupyter notebook lessons/06-balance/practice.en.ipynb`.
   Expected result: the notebook "Lesson 6. Center of mass and support area" opens in the browser.
2. Run the first two cells (Shift+Enter) and the cell "1. Center of mass".
   Expected result: robot mass 33.34 kg; your center of mass `(0.0033, 0.0001, 0.6919)` matches the MuJoCo numbers.
3. Run the cell "2. Support area".
   Expected result: a top view with a light-blue rectangle of the feet and a green cross for the center-of-mass projection
   almost in the middle of the rectangle, and the line `inside the support area: True`.
4. Run the cells of section 3, "What happens without the pin".
   Expected result: the cross has moved forward but is still inside the support area (`True`), and `stand_test` prints
   `'stood': False` with a fall time of about 1.6 s.
5. Run section 4 and look at the plot.
   Expected result: the green points (the robot stands) lie in a narrow band of the center-of-mass `x`, much shorter than the
   support area; the red crosses (falls) lie to the right, where the center of mass moved forward (waist angle closer to zero
   and above). The line under the plot gives the band limits.
6. In section 5 replace `0.0` in `my_pose` with a waist angle from the green zone and run the cell.
   Expected result: `'stood': True`, time about 5 s, a green cross inside the support area.
7. Optional: run section 6.
   Expected result: with actuator stiffness 1000 N·m/rad the same "arms forward" pose stands (`'stood': True`).
8. Optional: set `SHOW_VIEWER = True` and run the last cell.
   Expected result: a window with G1 in your pose. On macOS run through `mjpython` instead of `python`.

## Assignment: a pose in which the robot stands on its own

Checks the items "Find G1's center of mass…" and "Find a pose in which G1 stands for 5 s…". Takes ≈ 90 min.

Why: before any movement you need to know whether the robot will fall. The center of mass you compute yourself will be
needed in lesson 7.

Starter file: `lessons/06-balance/assignment.py`. Complete two functions in it.

1. `center_of_mass(model, data)` returns the center of mass of the whole robot in the world frame: three numbers `(x, y, z)`
   in meters.
2. `balanced_pose(model, data, arm_pitch)` returns a pose as a dictionary `{joint name: angle in rad}` in which G1 stands for
   5 s with its torso unpinned. Both arms are raised forward: `left_shoulder_pitch_joint` and `right_shoulder_pitch_joint`
   equal `arm_pitch`. Choose the other joints yourself, for example by tilting the waist with `waist_pitch_joint`.

Example for self-checking: `arm_pitch = -1.5`. To check: `set_pose(model, data, pose)` puts the robot in the pose, and
`stand_test(model, data, pose, 5.0)` lets it stand. Take joint names from the model (lesson 1).

Check your solution with your own command: `python tools/grade.py 6 lessons/06-balance/assignment.py`. The test checks more
than the example: it uses other poses for the center of mass (bent knee, waist tilt, arm to the side) and other arm angles.
A solution fitted to the example will not pass.

Hand in: the `assignment.py` file and the full output of `tools/grade.py`.

Grading criteria (the assignment is worth 9 points in the [grading](../grading.md)). The test `tests/lessons/test_lesson06.py`
checks: center-of-mass tolerance 1e-4 m (0.1 mm), standing time 5 s of simulation; the robot counts as fallen if the pelvis is below
0.6 m or the torso is tilted more than 26° from vertical.

| What we check | Full score | Partial score |
|---|---|---|
| `center_of_mass` matches MuJoCo in four poses (tests `test_center_of_mass_matches_mujoco`) | 3: all four pass | 1: of the four, only the `standing` test (the standing pose) passes |
| `balanced_pose` makes the robot stand for 5 s for six arm angles (−3.0, −2.5, −2.0, −1.5, −1.0, −0.5 rad) (`test_balanced_pose_stands_alone`) | 6: 1 for each angle | 0 for each angle where the robot falls |
| Pose angles are inside the joint ranges (`test_pose_angles_are_inside_joint_ranges`) | condition: without it the pose earns no points | 0 |

The test only passes or fails; it does not count points. The teacher awards the points in the table from the output of `tools/grade.py`.

??? note "Hint: the test fails with `NotImplementedError`"

    You have not replaced `raise NotImplementedError(...)` with your code. Start with `center_of_mass`: it is three lines
    using `model.body_mass` and `data.xipos`.

??? note "Hint: the center of mass does not match MuJoCo"

    Check that you did not include body 0 (the world) in the sum and that you divide by the sum of the masses, not by the
    number of bodies. Take positions from `data.xipos` (the body's center of mass), not from `data.xpos` (the origin of the
    body frame).

??? note "Hint: the pose is fitted to -1.5 and falls at other angles"

    A waist angle that works for one `arm_pitch` does not work for another. Loop over waist angles, call `set_pose` and
    `center_of_mass`, and pick the angle where the center-of-mass `x` is closest to the middle of the band from the
    practice. For `arm_pitch = -3` the reference waist angle is close to zero (0.02 rad); for `-1.5` it has to lean back (about -0.36 rad).

??? note "Hint: the projection is inside the support area, but the robot falls"

    That is normal, see "Why the robot stands or falls". Move the projection closer to the middle of the feet: the band
    where the robot stands is much shorter than the support area itself.

## Check yourself

1. What do you need to know about each body to find the center of mass of the robot?

    ??? note "Answer"

        The mass of the body and the position of its own center of mass in the world frame. The center of mass of the robot
        is the sum of "mass × position" divided by the sum of the masses.

2. The center-of-mass projection of a standing robot crosses the front edge of the support area. What happens and why?

    ??? note "Answer"

        The robot starts to fall forward: the floor cannot create a moment that would bring the center of mass back over
        the support, and gravity rotates the robot about the front edge of the support area.

3. How does the support area when standing on two feet differ from the area of the two soles?

    ??? note "Answer"

        It is larger: it is a convex polygon covering both feet and the gap between them. That is why the center-of-mass
        projection can be between the feet and the robot still stands.

4. In the lesson, with the arms raised, the center-of-mass projection is inside the support area, yet the robot falls. How
   do you explain this and what do you do?

    ??? note "Answer"

        Being inside the support area is necessary but not sufficient: actuators with finite stiffness sag under load, the
        torso tilts, and the center of mass moves further. Bring the projection back closer to the middle of the feet, for
        example by leaning the waist back, or make the actuators stiffer.

5. You chose a waist angle for `arm_pitch = -1.5`, and the pose falls for `arm_pitch = -2.5`. Why?

    ??? note "Answer"

        Arms at a different angle shift the center of mass differently, so you need a different tilt to compensate. Choose
        the waist angle for each arm angle from the position of the center of mass instead of reusing one number.

## Summary

- You compute the center of mass of the robot as the mass-weighted average of the body positions and compare it with MuJoCo.
- You build the support area from the foot points and draw the center-of-mass projection on it.
- You explain a fall by the projection leaving the support area, and you know that being inside is not enough.
- You find a pose in which G1 stands for 5 s with its torso unpinned and check it with the autograder.

Tell us how it went in the [feedback form](../feedback.md): where you got stuck matters most.

## Further reading

- [License of the G1 model in MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie/blob/main/unitree_g1/LICENSE) (BSD-3-Clause).
