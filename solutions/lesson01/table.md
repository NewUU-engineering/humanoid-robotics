# Образец решения: левая нога G1

Студентам не показывать. Значения взяты из модели `unitree_g1` (MuJoCo Menagerie, коммит `0b8773ab17a2472e819ac366cd9f73d4df352435`), углы в радианах.

| Сустав | Мин, рад | Макс, рад | Привод | Предел момента, Н·м |
|---|---|---|---|---|
| left_hip_pitch_joint | -2.53 | 2.88 | left_hip_pitch_joint | 88 |
| left_hip_roll_joint | -0.52 | 2.97 | left_hip_roll_joint | 139 |
| left_hip_yaw_joint | -2.76 | 2.76 | left_hip_yaw_joint | 88 |
| left_knee_joint | -0.09 | 2.88 | left_knee_joint | 139 |
| left_ankle_pitch_joint | -0.87 | 0.52 | left_ankle_pitch_joint | 50 |
| left_ankle_roll_joint | -0.26 | 0.26 | left_ankle_roll_joint | 50 |

Ответы на вопросы задания (левая нога):

- Самый узкий диапазон в градусах: `left_ankle_roll_joint`, от -0.26 до 0.26 рад, то есть 30° в сумме. Для сравнения: колено 170°, `ankle_pitch` 80°.
- Тип приводов: позиция. Для привода `gainprm[0] = 500` (это `kp`), `biasprm = [0, -500, -kv]`: момент равен `kp·(ctrl − угол) − kv·скорость`, а не самому `ctrl`.

Для проверяющего: ответы для двух конечностей, которые студент может взять вместо образца. Тип приводов везде позиция.

Правая нога (самый узкий диапазон: `right_ankle_roll_joint`, 30°; у `hip_roll` знаки зеркальны левой ноге):

| Сустав | Мин, рад | Макс, рад | Привод | Предел момента, Н·м | Диапазон, ° |
|---|---|---|---|---|---|
| right_hip_pitch_joint | -2.53 | 2.88 | right_hip_pitch_joint | 88 | 310 |
| right_hip_roll_joint | -2.97 | 0.52 | right_hip_roll_joint | 139 | 200 |
| right_hip_yaw_joint | -2.76 | 2.76 | right_hip_yaw_joint | 88 | 316 |
| right_knee_joint | -0.09 | 2.88 | right_knee_joint | 139 | 170 |
| right_ankle_pitch_joint | -0.87 | 0.52 | right_ankle_pitch_joint | 50 | 80 |
| right_ankle_roll_joint | -0.26 | 0.26 | right_ankle_roll_joint | 50 | 30 |

Левая рука (самый узкий диапазон: `left_elbow_joint`, 180°; следом `left_wrist_pitch_joint` и `left_wrist_yaw_joint`, по 185°):

| Сустав | Мин, рад | Макс, рад | Привод | Предел момента, Н·м | Диапазон, ° |
|---|---|---|---|---|---|
| left_shoulder_pitch_joint | -3.09 | 2.67 | left_shoulder_pitch_joint | 25 | 330 |
| left_shoulder_roll_joint | -1.59 | 2.25 | left_shoulder_roll_joint | 25 | 220 |
| left_shoulder_yaw_joint | -2.62 | 2.62 | left_shoulder_yaw_joint | 25 | 300 |
| left_elbow_joint | -1.05 | 2.09 | left_elbow_joint | 25 | 180 |
| left_wrist_roll_joint | -1.97 | 1.97 | left_wrist_roll_joint | 25 | 226 |
| left_wrist_pitch_joint | -1.61 | 1.61 | left_wrist_pitch_joint | 5 | 185 |
| left_wrist_yaw_joint | -1.61 | 1.61 | left_wrist_yaw_joint | 5 | 185 |
