# Instructor guide

This page is for whoever runs the course: where the materials and solutions are, how to check
assignments and how to update package versions without breaking the course for students.

## Where things are

- Lesson texts: `docs/lessons/` in the course repository, the lessons section on the site.
- Notebooks and code templates for students: `lessons/`.
- Sample solutions: `solutions/`, kept apart from the student materials. They are not published
  on the site; don't show them to students before grading. The course author decided to keep
  them in a separate private repository: clone it next to this one and set the path in
  `SOLUTIONS_DIR` (with `lesson00`, `lesson01`, ... inside, as in `solutions/`). Both `grade.py`
  and `uv run pytest` then read the samples from there. While the samples stay in `solutions/`,
  the course repository must remain private.
- Autograder tests: `tests/lessons/test_lessonNN.py`, where `NN` is the two-digit lesson number.

## How to check assignments

For autograded assignments, run one command in the repository root:

```
uv run python tools/grade.py <lesson number> <path to the student's solution>
```

How to read the result:

- Exit code `0` and all tests green: the solution passes the autograder.
- Red tests: the `assert` message (in Russian) says what is wrong. You can forward it to the
  student.
- Exit code `2`: there is no autograder for this lesson, or the solution file was not found.

What to check by hand, even when the autograder passes:

- the code is clear and has explanations;
- the video from the simulator shows what the assignment asks for;
- the final project report answers the assignment's questions.

Grade assignments without an autograder with the criteria table in the assignment itself.

## G1 model license

`unitree_g1/LICENSE` in Menagerie is BSD 3-Clause (Unitree Robotics, 2016–2023): use and redistribution, including
commercial, are allowed if the copyright notice and disclaimer are kept, and the copyright holder's name may not be used
for endorsement without permission. The course does not copy the model: students download it with `fetch_model.py`, and
the notice comes with the files. Source: https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/unitree_g1/LICENSE. This is a reading of the license text, not legal advice.

## Updating versions

Package versions are in `pyproject.toml` and `requirements.txt` and must match. The MuJoCo
Menagerie commit with the G1 model is pinned in `COMMIT` in `lessons/00-setup/fetch_model.py`.

1. Change the versions in both files, or `COMMIT` in `fetch_model.py`. After changing the commit, recheck the `njnt` and `nu` numbers in the lesson and the sample solution.
2. Run `uv sync`.
3. Run the environment check `uv run python lessons/00-setup/check_env.py`, the tests
   `uv run pytest` and every lesson notebook.
4. If joint names or ranges changed, update the lesson texts.
5. In the pull request, list the old and new versions and the OS you tested on.

Rollback: the stable version of the materials has a git tag. If an update breaks the setup,
rebuild the site from the previous tag and tell students to install the previous versions:
`pip install -r requirements.txt` from that tag.
