# Gumanoid robototexnika kursi

Gumanoid robot katta byudjetli laboratoriyaga xos narsadek tuyuladi: qimmat jihozlar, murakkab
matematika, ishlab chiqaruvchining dasturlari. Aslida birinchi qadamlarni oddiy noutbukda qilish
mumkin. Bu kursda siz bosqichma-bosqich MuJoCo simulyatorida Unitree G1 robotining modelini
boshqarishni o'rganasiz. Simulyatorda xatolar hech narsani buzmaydi: robot yiqildi — «reset»
tugmasini bosing va yana urinib ko'ring.

## Bu kurs kimlar uchun

- Texnik mutaxassisliklarning 1–2-kurs talabalari uchun.
- Robototexnikaga kirmoqchi bo'lgan muhandislar uchun.

Python'da ishonchli yozishni bilish kerak. Matematika va mexanikani oldindan bilish shart emas:
kerakli minimumni 2-mashg'ulotda ko'rib chiqamiz. Batafsil ma'lumot [Kirish talablari](prerequisites.md)
sahifasida.

## Siz nima qilasiz

Kurs oxirigacha siz:

- MuJoCo'ni o'rnatasiz va G1 modelini o'z kompyuteringizda ochasiz;
- robot qaysi jism, bo'g'in va yuritmalardan iborat ekanini aniqlaysiz;
- PD-regulyator yozasiz va robotni berilgan holatga keltirasiz;
- teskari kinematika yordamida robot kaftini nuqtaga yetkazasiz;
- holatlar ketma-ketligidan silliq harakat yig'asiz;
- og'irlik markaziga qarab robot nega turishi yoki yiqilishini tushunasiz;
- tayyor yurish kontrollerini ishga tushirasiz va robotni marshrut bo'ylab yurgizasiz.

Yakuniy loyihada bu ko'nikmalarni birlashtirasiz: robot holatlar ketma-ketligini bajaradi va
yiqilmaydi.

## Kurs qanday tuzilgan

Har bir mashg'ulot bu nima uchun kerakligi haqidagi savoldan boshlanadi, keyin qisqa material va
Jupyter-daftarda amaliyot keladi. Mashg'ulot oxirida o'zini tekshirish savollari va topshiriq
bor. Topshiriqlarning bir qismi avtomatik tekshiriladi: bitta buyruqni ishga tushirasiz va
nima ishlayotganini, nima ishlamayotganini darrov ko'rasiz.

Hammasi protsessorda bajariladi, NVIDIA videokartasi kerak emas. Haqiqiy robot, ROS 2 va
mustahkamlovchi o'qitish kursga kirmaydi: bu yerda siz poydevor qo'yasiz, keyin ularga o'tish
osonroq bo'ladi.

## Qayerdan boshlash kerak

1. [Kirish talablari](prerequisites.md)ni tekshiring.
2. [Kurs dasturi](syllabus.md)ni ko'ring: mashg'ulotlar tartibi va nimalarni o'rganishingiz.
3. [Topshiriqlar qanday baholanishini](grading.md) bilib oling.
4. Har bir mashg'ulotdan keyin [bizga aytib bering](feedback.md): nima bo'ldi va qayerda qiyin bo'ldi.
