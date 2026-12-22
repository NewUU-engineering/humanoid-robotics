# Prerequisites

The course is for people who already write Python but have not worked with robots yet. If you
can handle the entry test below, you know enough to start.

## What you need to know

- Python: functions, lists and dictionaries, loops, installing packages with `pip`.
- Maths and mechanics are optional: lesson 2 gives you the minimum.

## Your computer

- Windows, macOS or Linux.
- No NVIDIA graphics card needed, everything runs on the CPU.
- Internet access to install the packages and the robot model.

We will write down the exact OS version, memory and disk space after the pilot group, based on
real installations.

## Entry test

Answer the questions yourself, then open the answer. If more than two were hard, brush up on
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
