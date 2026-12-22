# Humanoid Robotics Course

A humanoid robot feels like something from a lab with a big budget: expensive hardware, hard
maths, vendor software. In fact, you can take the first steps on an ordinary laptop. In this
course you learn, one step at a time, to control a model of the Unitree G1 robot in the MuJoCo
simulator. Mistakes in a simulator break nothing: if the robot falls, press reset and try again.

## Who this course is for

- First- and second-year engineering students.
- Engineers who want to get into robotics.

You need to be comfortable writing Python. You don't need maths or mechanics in advance: lesson 2
covers the minimum you need. See [Prerequisites](prerequisites.md) for details.

## What you will build

By the end of the course you will:

- install MuJoCo and open the G1 model on your own computer;
- find out which bodies, joints and actuators the robot is made of;
- write a PD controller and put the robot into a given pose;
- move the robot's hand to a point with inverse kinematics;
- build a smooth motion from a sequence of poses;
- tell from the centre of mass why the robot stands or falls;
- run a ready-made walking controller and walk the robot along a route.

The final project brings these skills together: the robot performs a sequence of poses without
falling.

## How the course works

Each lesson starts with why the topic matters, then gives a short explanation and hands-on
practice in a Jupyter notebook. It ends with self-check questions and an assignment. Some
assignments are checked automatically: you run one command and see right away what works and
what doesn't.

Everything runs on the CPU, no NVIDIA graphics card needed. A real robot, ROS 2 and
reinforcement learning are out of scope: here you build the foundation that makes them easier
later.

## Where to start

1. Check the [prerequisites](prerequisites.md).
2. Read the [syllabus](syllabus.md): the order of lessons and what you will learn.
3. See [how assignments are graded](grading.md).
4. After each lesson, [tell us](feedback.md) what worked and where you got stuck.
