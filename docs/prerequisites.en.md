# Prerequisites

The course is for people who already write Python but have not worked with robots yet. If you
can handle the entry test below, you know enough to start.

## What you need to know

- Python: functions, lists and dictionaries, loops, installing packages with `pip`.
- Python: you can read code with classes and access object attributes (`model.nq`). You do not
  need to write your own classes.
- NumPy: you do not have to know arrays, but they are everywhere in the course. If you can
  create an array and add two arrays, that is enough; the lessons explain the rest.
- Python 3.12 or newer: the course packages do not install on older versions. Check `python --version`.
- Terminal: change a folder, run a Python script, create a virtual environment.
- Maths and mechanics are optional: lesson 2 gives you the minimum.

## Your computer

- Windows 10 or 11, macOS or Linux: any version that still gets updates will do.
- Any modern processor; it also runs on a laptop without a separate graphics card.
- No NVIDIA graphics card needed, everything runs on the CPU.
- Internet access to install the packages and the robot model.

We will write down the exact OS version, memory and disk space after the pilot group, based on
real installations.

## Entry test

Answer the questions yourself, then open the answer. If more than two of the eight were hard, brush up on
Python basics first.

1. What does this code print?

    ```python
    angles = [10, 20, 30]
    print(sum(angles) / len(angles))
    ```

    ??? note "Answer"

        `20.0`: the mean of three numbers. Division with `/` in Python always gives a float.

2. Write a function `clamp(x, low, high)` that returns `x`, but no less than `low` and no more
   than `high`.

    ??? note "Answer"

        ```python
        def clamp(x, low, high):
            return max(low, min(x, high))
        ```

3. You have a dictionary `pose = {"knee": 0.5, "hip": -0.2}`. How do you print the name and angle
   of each joint?

    ??? note "Answer"

        ```python
        for name, angle in pose.items():
            print(name, angle)
        ```

4. What happens on `pose["ankle"]` if there is no `"ankle"` key? How do you get `0.0` instead of
   an error?

    ??? note "Answer"

        You get a `KeyError`. `pose.get("ankle", 0.0)` returns `0.0` instead.

5. How do you install the `numpy` package and check that it is installed?

    ??? note "Answer"

        `pip install numpy`, then `python -c "import numpy; print(numpy.__version__)"`.

6. What does this code print?

    ```python
    for step in range(0, 10, 3):
        print(step)
    ```

    ??? note "Answer"

        `0`, `3`, `6`, `9`, each on its own line.

7. What does this code print?

    ```python
    import numpy as np

    a = np.array([1.0, 2.0, 3.0])
    b = np.array([10.0, 20.0, 30.0])
    print(a + b, a[1])
    ```

    ??? note "Answer"

        `[11. 22. 33.] 2.0`: arrays add element by element, and indices start at zero.

8. The object `robot` has an attribute `joints`, which is a number. How do you print it?

    ??? note "Answer"

        `print(robot.joints)`. An attribute is read with a dot and no parentheses: parentheses
        are for methods.
