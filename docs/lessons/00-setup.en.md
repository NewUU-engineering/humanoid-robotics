# Lesson 0: installing MuJoCo and the first G1 launch

## Why this matters

You downloaded the course, opened the first exercise, and Python answers `ModuleNotFoundError`. Or the robot window
won't open because your system needs a different launch command. Each such failure costs an hour, and you haven't
reached the robot yet. This lesson walks you through the setup once, carefully: at the end you have the right versions
installed, the G1 model loads, and the robot is on your screen.

You don't need an NVIDIA graphics card: MuJoCo computes physics on the CPU. Everything you install runs on an ordinary laptop.

## What you will learn

- Create a Python virtual environment and install packages exactly as listed in `requirements.txt`.
- Get the G1 model from MuJoCo Menagerie and point the course to it.
- Run the environment check script and read its output.
- Open G1 in the interactive MuJoCo viewer.
- Find the cause of a typical installation error from its message.

## Time

| Part | Time |
|---|---|
| Material | ≈ 20 min |
| Practice | ≈ 60 min |
| Assignment | ≈ 30 min |
| Check yourself | ≈ 10 min |
| Total | ≈ 2 h |

The [syllabus](../syllabus.md) estimates 3 h for this lesson: it includes a reserve for installation problems. We will refine
the real time after the pilot group.

## What the environment consists of

Think of a workshop. It has a machine (**MuJoCo**, the physics engine), a blueprint of the robot (the **G1 model**, a set
of files describing bodies and joints) and a toolbox (**Python packages**: `numpy`, `matplotlib`, `jupyter`). To make the course
behave the same for everyone, we fix the tool versions in `requirements.txt`.

A **virtual environment** is a separate `.venv` folder with its own copy of Python and packages. Course packages go there and
don't interfere with your other projects. The **viewer** is the MuJoCo window where you can rotate the camera and look at the robot.
**MuJoCo Menagerie** is a collection of ready-made robot models; `unitree_g1` lives in it. The model is not part of the course
repository: you download it separately into `third_party/`. The model version is pinned in `fetch_model.py`, so every student gets the same G1.

You will need:

- Python 3.12 or newer;
- Git;
- about 1 GB of free disk space and an internet connection;
- a terminal: PowerShell on Windows, Terminal on macOS and Linux.

Package versions: `mujoco==4.2.0`, `numpy==2.5.5`, `matplotlib==3.11.2`, `jupyter==1.1.1`. The exact list is in `requirements.txt`
at the repository root.

## Practice

!!! warning "Install packages only into the environment"

    If you run `pip install` without an activated environment, packages go into the system Python.
    Before installing, make sure `(.venv)` appears at the start of the terminal line.

Takes ≈ 60 min. Steps 1–4 depend on your system: follow the block for yours.

### Step 1. Get the course

1. Clone the course repository and go into its folder: `git clone https://github.com/NewUU-engineering/humanoid-robotics`, then `cd humanoid-robotics`.
   You should get: `ls` (`dir` on Windows) shows `requirements.txt` and `mkdocs.yml`.

### Steps 2–4. Environment and packages

=== "Windows"

    2. Check Python: `py --version`.
       You should get: `Python 3.12.x` or newer. If the command is missing, install Python from python.org and tick "Add python.exe to PATH".
    3. Create the environment: `py -m venv .venv`, then activate it: `.venv\Scripts\Activate.ps1`.
       You should get: `(.venv)` at the start of the line. If PowerShell blocks scripts, run once `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.
    4. Install packages: `python -m pip install -r requirements.txt`.
       You should get: `Successfully installed ...` at the end, with no red `ERROR` lines.

=== "macOS"

    2. Check Python: `python3 --version`.
       You should get: `Python 3.12.x` or newer. If it is older, install a new one from python.org or with `brew install python@3.12`.
    3. Create the environment: `python3 -m venv .venv`, then activate it: `source .venv/bin/activate`.
       You should get: `(.venv)` at the start of the line.
    4. Install packages: `python -m pip install -r requirements.txt`.
       You should get: `Successfully installed ...` at the end, with no red `ERROR` lines.

=== "Linux"

    2. Check Python: `python3 --version`.
       You should get: `Python 3.12.x` or newer. If it is older, install a new one with your distribution's package manager.
    3. Install the venv module if missing (Debian and Ubuntu: `sudo apt install python3-venv`), then create the environment: `python3 -m venv .venv` and activate it: `source .venv/bin/activate`.
       You should get: `(.venv)` at the start of the line.
    4. Install packages: `python -m pip install -r requirements.txt`.
       You should get: `Successfully installed ...` at the end, with no red `ERROR` lines.

### The G1 model

5. Download the G1 model: `python lessons/00-setup/fetch_model.py`. The script takes the `unitree_g1` folder from Menagerie at a pinned commit (about 40 MB) and puts it into `third_party/`.
   You should get: the file `third_party/mujoco_menagerie/unitree_g1/scene.xml` exists.
   If the repository is elsewhere, set the path in `G1_MODEL_PATH` (Windows PowerShell: `$env:G1_MODEL_PATH="C:\path\scene.xml"`, macOS and Linux: `export G1_MODEL_PATH=/path/scene.xml`).
6. Run the check: `python lessons/00-setup/check_env.py`.
   You should get: the last line `Окружение готово.` (the script prints in Russian: "Environment ready."), above it MuJoCo version `4.2.0` and the lines `Суставов (njnt): 30` and `Приводов (nu): 29`. The script reads the model and shows how many joints (`njnt`) and actuators (`nu`) it has. If your numbers differ, your model version is different: run `fetch_model.py` again.
7. Open the viewer. On all systems: `python lessons/00-setup/view_g1.py`.
   You should get: a window with the G1 robot. The left mouse button rotates the camera, the wheel zooms. Close the window when you are done.

## Common installation errors

??? note "`ModuleNotFoundError: No module named 'mujoco'`"

    The environment is not activated or the packages went into another Python. Check for `(.venv)` at the start of the line,
    activate the environment again and repeat `python -m pip install -r requirements.txt`.

??? note "`ERROR: Could not find a version that satisfies the requirement numpy==2.5.5`"

    Your Python is too old. The course packages need Python 3.12 or newer. Check `python --version`,
    install a newer one and create `.venv` again.

??? note "Model not found or `FileNotFoundError`"

    The model was not downloaded or sits in a different place. Run `python lessons/00-setup/fetch_model.py` and read its message. Check that `third_party/mujoco_menagerie/unitree_g1/scene.xml` exists,
    or set `G1_MODEL_PATH`. Run the scripts from the repository root.

??? note "macOS: `launch_passive` requires that the Python script be run under `mjpython`"

    You will not see this error in this lesson: `view_g1.py` uses `mujoco.viewer.launch`, which works with plain `python`. In later lessons that open the window through `launch_passive`, macOS needs `mjpython` instead of `python`. The macOS setup has not been tested on a real Mac yet: if the window does not open, try `mjpython lessons/00-setup/view_g1.py` and tell us through the feedback form.

??? note "Linux: the window does not open, GLFW or `DISPLAY` error"

    The window needs a graphical session. Log in to the desktop rather than over SSH. On Wayland, installing your distribution's
    OpenGL packages (for example `libgl1`) helps. `check_env.py` doesn't open a window and should pass without one.

??? note "Windows: `Activate.ps1 cannot be loaded because running scripts is disabled`"

    Run once `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` and activate the environment again.

??? note "`njnt` and `nu` differ from 30 and 29"

    The model was not downloaded at the pinned commit, for example by a manual `git clone`. Delete the `third_party/mujoco_menagerie` folder
    and run `python lessons/00-setup/fetch_model.py`.

??? note "The window opened black or empty"

    Update your graphics driver. If that doesn't help, note your computer model and OS and send them in [feedback](../feedback.md): we will add a fix here.

## Assignment: environment check

It checks the outcomes "Run the environment check script and read its output" and "Open G1 in the interactive MuJoCo viewer".
Why: if the environment doesn't work, there is no point in writing code, and when something fails you hand the reviewer
ready data to diagnose. Takes ≈ 30 min, including installation.

Submit:

1. The full text output of `python lessons/00-setup/check_env.py`.
2. A screenshot of the viewer window showing the whole robot. Add a caption saying what is shown and in which window.
3. One or two lines: which `njnt` and `nu` your script printed and why, in your opinion, they are not equal. It is a guess; lesson 1 gives the correct answer.

Grading criteria (the assignment is worth 5 points per [grading](../grading.md)):

| What we check | Full score | Partial score |
|---|---|---|
| Script output | 3: versions as in `requirements.txt`, the last line is present | 1: the script runs but versions differ or the last line is missing |
| Viewer screenshot | 1: the whole G1 robot is visible | 0: no screenshot or an empty scene |
| Answer about `njnt` and `nu` | 1: both numbers from your output are named and an explanation of why they differ is offered (any guess) | 0: no answer, or the numbers do not match the output |

## Check yourself

1. Why do you need a virtual environment?

    ??? note "Answer"

        Course packages go into a separate `.venv` folder and don't conflict with other projects. Versions come from `requirements.txt`, so everyone has the same ones.

2. What does `check_env.py` show if the G1 model is not downloaded?

    ??? note "Answer"

        A "model not found" message (in Russian) with the path and a hint how to download Menagerie or set `G1_MODEL_PATH`. The exit code is 1.

3. Why does macOS have the `mjpython` command, and does `view_g1.py` need it?

    ??? note "Answer"

        With `launch_passive` on macOS the window must open on the main thread, so the script is run through `mjpython`. `view_g1.py` calls `launch`, so plain `python` is enough.

4. You see `ModuleNotFoundError: No module named 'mujoco'` with the environment activated. What do you check first?

    ??? note "Answer"

        Whether `python -m pip install -r requirements.txt` was run in this very environment. You can see it from `(.venv)` at the start of the line and from `pip list`.

## Summary

- You created a virtual environment and installed packages with exact versions.
- You got the G1 model from Menagerie and can point the course to it.
- You check the environment with a script and understand its output.
- You open G1 in the viewer on your OS.
- You know where to look for the cause of a typical installation error.

Tell us how it went in the [feedback form](../feedback.md): where you got stuck matters most.
