---
name: g1-model-facts
description: "Берёт имена суставов, приводов и тел G1, их диапазоны и тип приводов из загруженной модели MuJoCo. Применять каждый раз, когда в тексте занятия, задании, тесте или образце решения нужны конкретные данные модели G1."
---

### Зачем
Данные модели G1 нельзя писать по памяти: имена и диапазоны зависят от закреплённого коммита Menagerie. Все факты о модели берутся из неё самой.

### Шаги
1. Проверить, что модель доступна: `uv run python lessons/00-setup/check_env.py`. Если файла нет, не придумывать данные, а написать в отчёте по задаче, что модель не найдена. Путь указан в `src/g1course/model.py`, переменная `G1_MODEL_PATH`.
2. Выгрузить суставы и приводы. Создать временный скрипт вне репозитория и запустить его через `uv run python <путь>`:
   ```python
   import mujoco
   from g1course.model import load_model
   m, d = load_model()
   J = mujoco.mjtObj.mjOBJ_JOINT
   A = mujoco.mjtObj.mjOBJ_ACTUATOR
   for i in range(m.njnt):
       print(i, mujoco.mj_id2name(m, J, i), m.jnt_type[i], m.jnt_limited[i], m.jnt_range[i])
   for i in range(m.nu):
       print(i, mujoco.mj_id2name(m, A, i), m.actuator_trnid[i][0], m.actuator_ctrlrange[i], m.actuator_gainprm[i][:3], m.actuator_biasprm[i][:3])
   ```
   Тип привода (момент или позиция) определить по `gainprm` и `biasprm`. Сверить результат с MJCF-файлом.
3. Для тел использовать `mjOBJ_BODY` и `m.nbody`. Для центра масс — `d.subtree_com` после `mujoco.mj_forward(m, d)`.
4. Перенести в материалы только то, что вывел скрипт. Рядом указать коммит Menagerie, на котором получены данные.
5. Временный скрипт в репозиторий не добавлять.

### Проверка
- Каждое имя сустава или привода в изменённых файлах находится в выводе скрипта (поиск по тексту).
- Диапазоны углов указаны в тех же единицах, что в модели. Если в тексте даны градусы, это написано явно.
- `uv run pytest` проходит.
