# 0-mashg'ulot: MuJoCo'ni o'rnatish va G1'ning birinchi ishga tushirilishi

## Bu sizga nima uchun kerak

Siz kursni yuklab oldingiz, birinchi mashqni ochdingiz, Python esa `ModuleNotFoundError` deb javob beryapti. Yoki
robot turgan oyna ochilmaydi, chunki sizning tizimingizda boshqacha ishga tushirish kerak. Har bunday nosozlik bir soatga
tushadi, robotgacha esa hali yetib bormagansiz. Bu mashg'ulot sizni o'rnatish bosqichlaridan bir marta va ehtiyotkorlik bilan
olib o'tadi: oxirida kerakli versiyalar o'rnatilgan, G1 modeli yuklanadi va robot ekranda ko'rinadi.

NVIDIA videokartasi kerak emas: MuJoCo fizikani protsessorda hisoblaydi. O'rnatadigan hamma narsangiz oddiy noutbukda ishlaydi.

## Nimalarni o'rganasiz

- Python virtual muhitini yaratish va unga paketlarni qat'iy `requirements.txt` bo'yicha o'rnatish.
- G1 modelini MuJoCo Menagerie'dan olish va unga yo'lni ko'rsatish.
- Muhitni tekshirish skriptini ishga tushirish va uning chiqishini o'qish.
- G1'ni MuJoCo'ning interaktiv ko'rish oynasida ochish.
- O'rnatishning odatiy xatosi sababini xabar matni bo'yicha topish.

## Vaqt

| Qism | Vaqt |
|---|---|
| Material | ≈ 20 daqiqa |
| Amaliyot | ≈ 60 daqiqa |
| Topshiriq | ≈ 30 daqiqa |
| O'zingizni tekshiring | ≈ 10 daqiqa |
| Jami | ≈ 2 soat |

Mashg'ulotning umumiy bahosi [kurs dasturida](../syllabus.md) — 3 soat: unda o'rnatish nosozliklari uchun zaxira bor.
Haqiqiy vaqtni sinov guruhidan keyin aniqlashtiramiz.

## Muhit nimadan iborat

Ustaxonani tasavvur qiling. Unda dastgoh (**MuJoCo** — fizika dvigateli), robot chizmasi (**G1 modeli** — jismlar va
bo'g'inlar tavsifi bor fayllar to'plami) va asboblar qutisi (**Python-paketlar**: `numpy`, `matplotlib`, `jupyter`) bor.
Kurs hammada bir xil ishlashi uchun asboblar versiyalarini `requirements.txt` faylida qotirib qo'yamiz.

**Virtual muhit** — bu Python va paketlarning o'z nusxasi bor alohida `.venv` papkasi. Kurs paketlari
shu yerga o'rnatiladi va boshqa loyihalaringizga xalaqit bermaydi. **Ko'rish oynasi** — kamerani aylantirib, robotga qarash
mumkin bo'lgan MuJoCo oynasi. **MuJoCo Menagerie** — robotlarning tayyor modellari to'plami, `unitree_g1` shu yerda turadi. Model kurs
repozitoriysiga kirmaydi: uni `third_party/` papkasiga alohida yuklab olasiz.

Nimalar kerak bo'ladi:

- Python 3.12 yoki yangiroq;
- Git;
- diskda taxminan 1 GB bo'sh joy va internetga kirish;
- terminal: Windows'da PowerShell, macOS va Linux'da Terminal.

Model versiyasi `fetch_model.py`da qotirilgan: shunda barcha talabalarda bir xil G1 bo'ladi.

Paket versiyalari: `mujoco==4.2.0`, `numpy==2.5.5`, `matplotlib==3.11.2`, `jupyter==1.1.1`. Ularning aniq ro'yxati
repozitoriy ildizidagi `requirements.txt`da.

## Amaliyot

!!! warning "Paketlarni faqat muhitga o'rnating"

    `pip install` faollashtirilgan muhitsiz bajarilsa, paketlar tizim Python'iga tushadi.
    O'rnatishdan oldin terminal qatori boshida `(.venv)` turganiga ishonch hosil qiling.

Taxminan ≈ 60 daqiqa oladi. 1–4-qadamlar tizimga bog'liq: o'zingizniki uchun blokni bajaring.

### 1-qadam. Kursni oling

1. Kurs repozitoriysini klonlang va uning papkasiga o'ting: `git clone https://github.com/NewUU-engineering/humanoid-robotics`, so'ng `cd humanoid-robotics`.
   Nima chiqishi kerak: `ls` buyrug'i (Windows'da `dir`) `requirements.txt` va `mkdocs.yml` fayllarini ko'rsatadi.

### 2–4-qadamlar. Muhit va paketlar

=== "Windows"

    2. Python'ni tekshiring: `py --version`.
       Nima chiqishi kerak: `Python 3.12.x` yoki yangiroq. Buyruq topilmasa, Python'ni python.org'dan o'rnating va «Add python.exe to PATH» belgisini qo'ying.
    3. Muhitni yarating: `py -m venv .venv`, so'ng faollashtiring: `.venv\Scripts\Activate.ps1`.
       Nima chiqishi kerak: qator boshida `(.venv)` paydo bo'ldi. PowerShell skriptlarni taqiqlasa, bir marta `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` buyrug'ini bajaring.
    4. Paketlarni o'rnating: `python -m pip install -r requirements.txt`.
       Nima chiqishi kerak: oxirida qizil `ERROR` qatorlarisiz `Successfully installed ...`.

=== "macOS"

    2. Python'ni tekshiring: `python3 --version`.
       Nima chiqishi kerak: `Python 3.12.x` yoki yangiroq. Versiya eskiroq bo'lsa, yangisini python.org'dan yoki `brew install python@3.12` orqali o'rnating.
    3. Muhitni yarating: `python3 -m venv .venv`, so'ng faollashtiring: `source .venv/bin/activate`.
       Nima chiqishi kerak: qator boshida `(.venv)` paydo bo'ldi.
    4. Paketlarni o'rnating: `python -m pip install -r requirements.txt`.
       Nima chiqishi kerak: oxirida qizil `ERROR` qatorlarisiz `Successfully installed ...`.

=== "Linux"

    2. Python'ni tekshiring: `python3 --version`.
       Nima chiqishi kerak: `Python 3.12.x` yoki yangiroq. Versiya eskiroq bo'lsa, yangisini distributivingiz paket menejeri orqali o'rnating.
    3. Muhitlar modulini o'rnating, agar u bo'lmasa (Debian va Ubuntu: `sudo apt install python3-venv`), so'ng muhitni yarating: `python3 -m venv .venv` va faollashtiring: `source .venv/bin/activate`.
       Nima chiqishi kerak: qator boshida `(.venv)` paydo bo'ldi.
    4. Paketlarni o'rnating: `python -m pip install -r requirements.txt`.
       Nima chiqishi kerak: oxirida qizil `ERROR` qatorlarisiz `Successfully installed ...`.

### G1 modeli

5. G1 modelini yuklab oling: `python lessons/00-setup/fetch_model.py`. Skript Menagerie'dan `unitree_g1` papkasini qotirilgan commit bo'yicha oladi (taxminan 40 MB) va `third_party/`ga qo'yadi.
   Nima chiqishi kerak: `third_party/mujoco_menagerie/unitree_g1/scene.xml` fayli mavjud.
   Repozitoriy boshqa joyda turgan bo'lsa, yo'lni `G1_MODEL_PATH` o'zgaruvchisiga bering (Windows PowerShell: `$env:G1_MODEL_PATH="C:\yo'l\scene.xml"`, macOS va Linux: `export G1_MODEL_PATH=/yo'l/scene.xml`).
6. Tekshiruvni ishga tushiring: `python lessons/00-setup/check_env.py`.
   Nima chiqishi kerak: oxirgi qator `Окружение готово.` (skript rus tilida chop etadi: «Muhit tayyor.»), undan yuqorida MuJoCo versiyasi `4.2.0` va `Суставов (njnt): 30` hamda `Приводов (nu): 29` qatorlari. Skript modelni o'qiydi va unda nechta bo'g'in (`njnt`) va yuritma (`nu`) borligini ko'rsatadi. Sonlar boshqacha bo'lsa, sizda model versiyasi boshqa: `fetch_model.py`ni yana ishga tushiring.
7. Ko'rish oynasini oching. Barcha tizimlarda: `python lessons/00-setup/view_g1.py`.
   Nima chiqishi kerak: G1 roboti turgan oyna. Sichqonchaning chap tugmasi kamerani aylantiradi, g'ildirak yaqinlashtiradi. Qarab bo'lgach, oynani yoping.

## O'rnatishdagi odatiy xatolar

??? note "`ModuleNotFoundError: No module named 'mujoco'`"

    Muhit faollashtirilmagan yoki paketlar boshqa Python'ga o'rnatilgan. Qator boshidagi `(.venv)`ni tekshiring,
    muhitni qaytadan faollashtiring va `python -m pip install -r requirements.txt`ni takrorlang.

??? note "`ERROR: Could not find a version that satisfies the requirement numpy==2.5.5`"

    Sizda Python eski. Kurs paketlari Python 3.12 yoki yangiroq versiyani talab qiladi. `python --version`ni tekshiring,
    yangi versiyani o'rnating va `.venv`ni qaytadan yarating.

??? note "Model topilmadi yoki `FileNotFoundError`"

    Model yuklanmagan yoki boshqa joyda turibdi. `python lessons/00-setup/fetch_model.py`ni ishga tushiring va uning xabarini o'qing. `third_party/mujoco_menagerie/unitree_g1/scene.xml` fayli borligini tekshiring
    yoki `G1_MODEL_PATH`ni bering. Skriptlarni repozitoriy ildizidan ishga tushiring.

??? note "macOS: `launch_passive` requires that the Python script be run under `mjpython`"

    Bu xatoni siz shu mashg'ulotda ko'rmaysiz: `view_g1.py` skripti `mujoco.viewer.launch`dan foydalanadi va unga `python` yetarli. Lekin
    oyna `launch_passive` orqali ochiladigan keyingi mashg'ulotlarda macOS'da `python` o'rniga `mjpython` buyrug'i kerak bo'ladi. macOS'da ishga tushirishni o'rnatish hali haqiqiy Mac'da tekshirilmagan: oyna ochilmasa, `mjpython lessons/00-setup/view_g1.py`ni sinab ko'ring va bu haqda fikr-mulohaza shakli orqali xabar bering.

??? note "Linux: oyna ochilmaydi, GLFW yoki `DISPLAY` xatosi"

    Oyna uchun grafik sessiya kerak. SSH orqali emas, ish stoliga kiring. Wayland'da distributivingizning
    OpenGL paketlarini (masalan, `libgl1`) o'rnatish yordam beradi. `check_env.py` tekshiruvi oynani ochmaydi va usiz ham o'tishi kerak.

??? note "Windows: `Activate.ps1 cannot be loaded because running scripts is disabled`"

    Bir marta `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` buyrug'ini bajaring va muhitni yana faollashtiring.

??? note "`njnt` va `nu` 30 va 29 dan farq qiladi"

    Model qotirilgan commit bo'yicha yuklanmagan, masalan, qo'lda `git clone` orqali. `third_party/mujoco_menagerie` papkasini o'chiring
    va `python lessons/00-setup/fetch_model.py`ni ishga tushiring.

??? note "Oyna qora yoki bo'sh ochildi"

    Videokarta drayverini yangilang. Yordam bermasa, kompyuter modeli va OT'ni yozib, [fikr-mulohazada](../feedback.md) yuboring: yechimni shu yerga qo'shamiz.

## Topshiriq: muhitni tekshirish

«Muhitni tekshirish skriptini ishga tushirish va uning chiqishini o'qish» hamda «G1'ni ko'rish oynasida ochish» bandlarini tekshiradi.
Nima uchun: muhit ishlamasa, keyin kod yozishning ma'nosi yo'q, xato bo'lganda esa tekshiruvchiga
tahlil uchun tayyor ma'lumotni ko'rsatasiz. Taxminan ≈ 30 daqiqa oladi, o'rnatish bilan birga.

Topshiring:

1. `python lessons/00-setup/check_env.py` chiqishining to'liq matni.
2. Ko'rish oynasining skrinshoti, unda butun robot ko'rinsin. Skrinshot tavsifi: unda nima bor va qaysi oynada.
3. Bir-ikki qatorli javob: skriptingiz qaysi `njnt` va `nu` sonlarini chop etdi va sizningcha, nega ular teng emas. Bu taxmin, to'g'ri javobni 1-mashg'ulot beradi.

Baholash mezonlari (topshiriq [baholash](../grading.md) bo'yicha 5 ball turadi):

| Nimani tekshiramiz | To'liq ball | Qisman ball |
|---|---|---|
| Skript chiqishi | 3: versiyalar `requirements.txt`dagidek, `Окружение готово.` bor | 1: skript ishga tushadi, lekin versiyalar boshqa yoki oxirgi qator yo'q |
| Ko'rish oynasi skrinshoti | 1: butun G1 robot ko'rinadi | 0: skrinshot yo'q yoki sahna bo'sh |
| `njnt` va `nu` haqida javob | 1: chiqishingizdagi ikkala son nomlangan va ular nega farq qilishi haqida tushuntirish taklif qilingan (istalgan taxmin) | 0: javob yo'q yoki sonlar chiqish bilan mos kelmaydi |

## O'zingizni tekshiring

1. Virtual muhit nima uchun kerak?

    ??? note "Javob"

        Kurs paketlari alohida `.venv` papkasiga o'rnatiladi va boshqa loyihalar bilan to'qnashmaydi. Versiyalar `requirements.txt`dan olinadi, shuning uchun hammada bir xil.

2. G1 modeli yuklanmagan bo'lsa, `check_env.py` nimani ko'rsatadi?

    ??? note "Javob"

        Yo'l bilan «Модель не найдена» xabarini va Menagerie'ni qanday yuklash yoki `G1_MODEL_PATH`ni qanday berish haqida maslahatni. Chiqish kodi 1 bo'ladi.

3. macOS'da `mjpython` buyrug'i nima uchun kerak va u `view_g1.py` uchun kerakmi?

    ??? note "Javob"

        macOS'da `launch_passive` uchun oyna asosiy oqimda ochilishi kerak, shuning uchun skript `mjpython` orqali ishga tushiriladi. `view_g1.py` `launch`ni chaqiradi va unga `python` yetarli.

4. Muhit faollashtirilgan bo'lsa ham, `ModuleNotFoundError: No module named 'mujoco'` xatosini ko'ryapsiz. Birinchi navbatda nimani tekshirish kerak?

    ??? note "Javob"

        `python -m pip install -r requirements.txt` aynan shu muhitda bajarilganmi. Buni qator boshidagi `(.venv)` va `pip list` orqali ko'rish mumkin.

## Xulosa

- Siz virtual muhit yaratdingiz va paketlarni aniq versiyalar bilan o'rnatdingiz.
- Siz G1 modelini Menagerie'dan oldingiz va unga yo'lni ko'rsata olasiz.
- Siz muhitni skript bilan tekshirasiz va uning chiqishini tushunasiz.
- Siz G1'ni o'z OT'ingizdagi ko'rish oynasida ochasiz.
- Siz o'rnatishning odatiy xatosi sababini qayerdan izlashni bilasiz.

Hammasi qanday o'tganini [fikr-mulohaza shaklida](../feedback.md) aytib bering: qayerda qotib qolganingiz ayniqsa muhim.
