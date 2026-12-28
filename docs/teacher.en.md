# Instructor guide

This page is for whoever runs the course: where the materials and solutions are, how to check
assignments and how to update package versions without breaking the course for students.

## Where things are

- Lesson texts: `docs/lessons/` in the course repository, the lessons section on the site.
- Notebooks and code templates for students: `lessons/`.
- Sample solutions: the separate private repository `NewUU-engineering/humanoid-robotics-solutions`
  (folders `lesson00`, `lesson01`, ... and write-ups `00-setup.md`, `02-math.md`, ...). They are not in
  the course repository or on the site; don't show them to students before grading.
  Clone that repository next to the course and set its path in `SOLUTIONS_DIR`.
- Autograder tests: `tests/lessons/test_lessonNN.py`, where `NN` is the two-digit lesson number.
  They exist for lessons 0-5 for now (for lesson 0 the file is the `check_env.py` report the student submits).
  Lessons 6 and 7 are not in this repository yet (tasks 8 and 9), so they have no autograder either:
  those tasks will add them, under the same rule. Shared sample lookup is in
  `tests/lessons/_samples.py`.

How the tests pick a solution: if `STUDENT_SOLUTION` is set, that file is checked; otherwise the sample
from `SOLUTIONS_DIR`; if neither is set, the sample checks are skipped
(`pytest.skip`) with a reason. If `SOLUTIONS_DIR` is set but the file is missing, the test fails, so a typo in the path is not mistaken for success. So `./check.sh` and CI pass without the private repository.

To check the samples themselves:

```
SOLUTIONS_DIR=../humanoid-robotics-solutions ./check.sh
```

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
