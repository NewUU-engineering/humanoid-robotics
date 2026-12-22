# Syllabus

The course goes from simple to hard: first you open the robot model and learn to read it, then
you move single joints, then the whole body, and at the end you run walking. Each lesson builds
on the one before, so take them in order.

## What you will learn

After the course you will be able to:

| # | Outcome | Where it is checked |
|---|---|---|
| 1 | Install MuJoCo, load the G1 model and find bodies, joints and actuators in the model file | Lessons 0 and 1 |
| 2 | Explain coordinate frames and rotations to the extent you need for working with a robot | Lesson 2 |
| 3 | Write a PD controller, hold a joint at a target angle, put the robot into a given pose | Lesson 3 |
| 4 | Compute the hand position and move it to a point with simple numerical inverse kinematics | Lesson 4 |
| 5 | Build a smooth motion from a sequence of poses | Lesson 5 |
| 6 | Explain why the robot falls from where its centre of mass is relative to the feet | Lesson 6 |
| 7 | Run a ready-made walking controller and change its input commands | Lesson 7 |

The final project checks outcomes 3–6 together.

## Lessons

| Lesson | Topic |
|---|---|
| 0 | Installing MuJoCo and first run of G1 |
| 1 | What a robot model is made of |
| 2 | Maths for the robot |
| 3 | Joint control and the PD controller |
| 4 | Forward and inverse kinematics of the arm |
| 5 | Smooth motions and trajectories |
| 6 | Centre of mass and balance |
| 7 | Running a ready-made walking controller |
| — | Final project |

Each lesson says at the start how long each part takes. We will refine the first estimates
after the pilot group.

## Out of scope

A real robot, ROS 2, reinforcement learning, simulators that need an NVIDIA graphics card, and
full courses in control theory and mechanics. These are the next steps, and the course makes
them easier.
