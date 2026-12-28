# O'qituvchi uchun qo'llanma

Bu sahifa kursni olib boradigan kishi uchun: materiallar va yechimlar qayerda turadi,
topshiriqlarni qanday tekshirish va talabalarga kursni buzmasdan paket versiyalarini qanday
yangilash kerak.

## Nima qayerda turadi

- Mashg'ulot matnlari: kurs repozitoriysidagi `docs/lessons/`, saytda mashg'ulotlar bo'limi.
- Talabalar uchun daftarlar va kod qoliplari: `lessons/`.
- Yechim namunalari: alohida yopiq repozitoriy `NewUU-engineering/humanoid-robotics-solutions`
  (`lesson00`, `lesson01` va hokazo papkalar hamda `00-setup.md`, `02-math.md`, … tahlillari).
  Kurs repozitoriysida ular yo'q, saytga tushmaydi, talabalarga tekshiruvgacha ularni
  ko'rsatmang. Repozitoriyni kursning yoniga klonlang va yo'lni `SOLUTIONS_DIR` o'zgaruvchisiga
  bering.
- Avtomatik tekshiruvlar: `tests/lessons/test_lessonNN.py`, bunda `NN` — mashg'ulotning ikki
  xonali raqami. Hozir ular 0–5-mashg'ulotlar uchun bor (0-mashg'ulot uchun talaba fayl sifatida
  yuboradigan `check_env.py` hisoboti tekshiriladi). 6 va 7-mashg'ulotlar kurs repozitoriysida
  hali yo'q (8 va 9-vazifalar), shuning uchun ular uchun avtomatik tekshiruvlar ham yo'q: ularni
  shu mashg'ulotlarning vazifalari qo'shadi, shundan keyin ular xuddi shu qoida bo'yicha ishlaydi.
  Namunalarning umumiy qidiruvi `tests/lessons/_samples.py`da.

Testlar yechimni qanday tanlaydi: `STUDENT_SOLUTION` berilgan bo'lsa, o'sha tekshiriladi; aks
holda `SOLUTIONS_DIR`dagi namuna; ikkalasi ham berilmagan bo'lsa, namunalarni tekshirish sababi
ko'rsatilib o'tkazib yuboriladi (`pytest.skip`). `SOLUTIONS_DIR` berilgan, lekin undagi fayl
yo'q bo'lsa, test yiqiladi: yo'ldagi xato muvaffaqiyat bo'lib o'tmaydi. Shuning uchun `./check.sh`
va CI yopiq repozitoriysiz o'tadi.

Namunalarning o'zini tekshirish:

```
SOLUTIONS_DIR=../humanoid-robotics-solutions ./check.sh
```

## Topshiriqlarni qanday tekshirish

Avtomatik tekshiruvli topshiriqlar uchun repozitoriy ildizida bitta buyruqni ishga tushiring:

```
uv run python tools/grade.py <mashg'ulot raqami> <talaba yechimi yo'li>
```

Natijani qanday o'qish:

- Chiqish kodi `0` va barcha testlar yashil: yechim avtomatik tekshiruvdan o'tadi.
- Qizil testlar: `assert` xabarida rus tilida nima noto'g'ri ekani yozilgan. Bu xabarni talabaga
  yuborish mumkin.
- Chiqish kodi `2`: bu mashg'ulot uchun avtomatik tekshiruv yo'q yoki yechim fayli topilmadi.

Avtomatik tekshiruv o'tgan bo'lsa ham, qo'lda tekshirish kerak bo'lgan narsalar:

- kod tushunarli va unda izohlar bor;
- simulyatordan olingan video topshiriq so'ragan narsani ko'rsatadi;
- yakuniy loyiha hisoboti topshiriq savollariga javob beradi.

Avtomatik tekshiruvsiz topshiriqlarni topshiriqning o'zidagi mezonlar jadvali bo'yicha baholang.

## G1 modeli litsenziyasi

Menagerie'dagi `unitree_g1/LICENSE` fayli — BSD 3-Clause (Unitree Robotics, 2016–2023):
tijorat maqsadlari ham kiradigan foydalanish va tarqatish mualliflik huquqi to'g'risidagi
xabarnoma va kafolatdan voz kechish saqlansa ruxsat etiladi, huquq egasining nomini esa
ruxsatsiz reklama uchun ishlatib bo'lmaydi. Kurs modelni nusxalamaydi: talabalar uni
`fetch_model.py` skripti bilan o'zlari yuklab oladi, xabarnoma fayllar bilan birga keladi.
Manba: https://github.com/google-deepmind/mujoco_menagerie/blob/0b8773ab17a2472e819ac366cd9f73d4df352435/unitree_g1/LICENSE. Bu litsenziya matnini tekshirish, yuridik maslahat emas.

## Versiyalarni yangilash

Paket versiyalari `pyproject.toml` va `requirements.txt`da yozilgan va bir xil bo'lishi kerak.
Versiyalar tekshirilgan to'plamga mahkamlangan: mujoco 4.2.0, numpy 2.5.5, matplotlib 3.11.2,
jupyter 1.1.1 (Python 3.12, Linux; macOS va Windows hali tekshirilmagan). G1 modeli bor MuJoCo
Menagerie commit'i `lessons/00-setup/fetch_model.py`dagi `COMMIT`da mahkamlangan.

1. Ikkala fayldagi versiyalarni yoki `fetch_model.py`dagi `COMMIT`ni o'zgartiring. Commit
   almashtirilgandan keyin mashg'ulot va yechim namunasidagi `njnt` va `nu` sonlarini solishtiring.
2. `uv sync` bajaring.
3. Muhitni tekshirishni `uv run python lessons/00-setup/check_env.py`, testlarni
   `uv run pytest` va mashg'ulotlarning barcha daftarlarini ishga tushiring.
4. Bo'g'in nomlari yoki ularning diapazonlari o'zgargan bo'lsa, mashg'ulot matnlarini yangilang.
5. Pull request'ga eski va yangi versiyalarni hamda qaysi OT'da tekshirilganini yozing.

Orqaga qaytarish: materiallarning barqaror versiyasi git-teg bilan belgilangan. Yangilash
ishga tushirishni buzgan bo'lsa, saytni oldingi tegdan qayta yig'ing va talabalarga avvalgi
versiyalarni o'rnatish buyrug'ini bering: shu tegdagi `pip install -r requirements.txt`.
