# Kirish talablari

Kurs Python'da yozishni biladigan, lekin hali robotlar bilan ishlamagan kishilar uchun
mo'ljallangan. Quyidagi kirish testini uddalasangiz, boshlash uchun bilimingiz yetarli.

## Nimalarni bilish kerak

- Python: funksiyalar, ro'yxatlar va lug'atlar, sikllar, `pip` orqali paketlarni o'rnatish.
- Python: sinflar bilan yozilgan kodni o'qiy olish va obyekt atributlariga murojaat qilish
  (`model.nq`). O'z sinflaringizni yozish shart emas.
- NumPy: massivlarni oldindan bilish shart emas, lekin kursda ular hamma joyda uchraydi. Massiv
  yarata olsangiz va ikki massivni qo'sha olsangiz, bu yetarli; qolganini mashg'ulotlar
  tushuntiradi.
- Python 3.12 yoki yangiroq: kurs paketlari eskiroq versiyalarga o'rnatilmaydi. `python --version`
  buyrug'ini tekshiring.
- Terminal: papkaga o'tish, Python-skriptni ishga tushirish, virtual muhit yaratish.
- Matematika va mexanika shart emas: kerakli minimumni 2-mashg'ulot beradi.

## Kompyuter

- Windows 10 yoki 11, macOS yoki Linux: yangilanishlari hali chiqayotgan istalgan versiya mos.
- Protsessor istalgan zamonaviy bo'lishi mumkin, alohida videokartasiz noutbukda ham ishlaydi.
- NVIDIA videokartasi kerak emas, hammasi protsessorda ishlaydi.
- Paketlar va robot modelini o'rnatish uchun internetga kirish.

Tizim versiyasi, xotira va diskdagi joy bo'yicha aniq talablarni sinov guruhidan keyin, haqiqiy
o'rnatishlarga qarab yozamiz.

## Kirish testi

Savollarga o'zingiz javob bering, keyin javobni oching. Sakkiztadan ikkitadan ko'pi qiyin bo'lsa,
avval Python asoslarini takrorlang.

1. Bu kod nima chop etadi?

    ```python
    angles = [10, 20, 30]
    print(sum(angles) / len(angles))
    ```

    ??? note "Javob"

        `20.0`: uchta sonning o'rtachasi. Python'da `/` bo'lish har doim kasr son beradi.

2. `x`ni qaytaradigan, lekin `low`dan kichik va `high`dan katta bo'lmaydigan `clamp(x, low, high)`
   funksiyasini yozing.

    ??? note "Javob"

        ```python
        def clamp(x, low, high):
            return max(low, min(x, high))
        ```

3. `pose = {"knee": 0.5, "hip": -0.2}` lug'ati bor. Har bir bo'g'inning nomi va burchagini qanday
   chop etish mumkin?

    ??? note "Javob"

        ```python
        for name, angle in pose.items():
            print(name, angle)
        ```

4. Lug'atda `"ankle"` kaliti bo'lmasa, `pose["ankle"]` nima qiladi? Xato o'rniga `0.0`ni qanday
   olish mumkin?

    ??? note "Javob"

        `KeyError` xatosi chiqadi. Uning o'rniga `pose.get("ankle", 0.0)` `0.0`ni qaytaradi.

5. `numpy` paketini qanday o'rnatish va o'rnatilganini qanday tekshirish mumkin?

    ??? note "Javob"

        `pip install numpy`, so'ng `python -c "import numpy; print(numpy.__version__)"`.

6. Kod nima chop etadi?

    ```python
    for step in range(0, 10, 3):
        print(step)
    ```

    ??? note "Javob"

        `0`, `3`, `6`, `9`, har bir son alohida qatorda.

7. Kod nima chop etadi?

    ```python
    import numpy as np

    a = np.array([1.0, 2.0, 3.0])
    b = np.array([10.0, 20.0, 30.0])
    print(a + b, a[1])
    ```

    ??? note "Javob"

        `[11. 22. 33.] 2.0`: massivlar element bo'yicha qo'shiladi, indekslar noldan boshlanadi.

8. `robot` obyektida `joints` atributi bor, bu son. Uning qiymatini qanday chop etish mumkin?

    ??? note "Javob"

        `print(robot.joints)`. Atribut nuqta orqali o'qiladi, qavssiz: qavslar metodlar uchun kerak.
