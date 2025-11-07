#  1. *args orqali istalgancha son qabul qilib, ularning yig‘indisini hisoblaydigan funksiya yozing.
def yigindi(*args):
    return sum(args)

print(yigindi(2, 4, 6, 8))  

print("_" * 30 )

#  2. *args orqali istalgancha son qabul qilib, eng kattasini qaytaradigan funksiya yozing.
def katta(*args):
    return max(args)
print(katta(3, 9, 1, 7)) 

print("_" * 30)

#  3. *args orqali bir nechta so‘zlarni qabul qilib, ularni bitta satrga birlashtiradigan funksiya yozing.
def soz(*args):
    matn = ""
    for soz in args:
        matn = matn + soz + " "
    return matn
print(soz("Salom", "dunyo", "yaxshimisiz"))

print("_" * 30)


#  4. *args orqali kiritilgan sonlarning o‘rtacha qiymatini hisoblaydigan funksiya yozing.
def ortacha_son(*args):
    son = 0
    for i in args:
        son = son + i
    return son / len(args)

print(ortacha_son(  10, 20, 30, 40,))

print("_" * 30)

#  5. **kwargs orqali xodim haqida ma’lumotlar (ism, yosh, lavozim) qabul qilib, ularni ekranga chiqaruvchi funksiya yozing.
def malumot(**kwargs):
    for qol in kwargs.keys():
        print(kwargs[qol])

malumot(  ism="Muhammadamin", familiya="Xakimjonov", yosh=15,  )

print("_" * 30)

#  6.  **kwargs orqali talaba haqidagi ma’lumotlarni qabul qilib, ularni matn shaklida qaytaruvchi funksiya yozing.
def malumot2(*args, **kwargs):
    for qol in args:
        print(qol,end="--")
    print()
    for qol in kwargs.keys():
        print(kwargs[qol])
malumot2(14,"salom" , 15, True, 23,"hayr" , 342, [15,23,54,67,78,82,21], ism="Azizbek", familiya="Jamolov", yosh=13)

print("_" * 30)

#  7.  *args va **kwargs ni birgalikda ishlatib, raqamlar ustida turli amallarni bajaruvchi funksiya yozing (masalan: yig‘indi, ko‘paytma).
def hisobla(*args, **kwargs):
    for kalit in kwargs:          
        amal = kwargs[kalit]      
    if amal == "+":
        son = 0

        for i in args:
            son = son + i
        return son

    elif amal == "*":
        son = 1

        for i in args:
            son = son * i
        return son

print(hisobla(2, 3, 4, amal="+"))
print(hisobla(2, 3, 4, amal="*"))

print("_" * 30)

#  8.  **kwargs yordamida foydalanuvchi haqidagi istalgan ma’lumotni qabul qilib, lug‘at sifatida qaytaruvchi funksiya yozing.
def foydalanuvchi_malumotlari(**kwargs):
    return kwargs
print(foydalanuvchi_malumotlari(ism="Akmal", yosh=23, shahar="Toshkent"))

print("_" * 30)

#  9.   *args orqali mahsulot narxlarini, **kwargs orqali chegirma foizini qabul qilib, umumiy to‘lov summasini hisoblovchi funksiya yozing.
def tolov_summa(*args, **kwargs):
    chegirma = kwargs['chegirma']
    jami = 0
    for narx in args:
        jami = jami + narx
    return jami - (jami * chegirma / 100)

print("_" * 30)

#  10.  *args orqali ismlar, **kwargs orqali tildagi salom so‘zini qabul qilib, har bir ismga salom so‘zi bilan murojaat qiluvchi funksiya yozing.
def salom_ber(*args, **kwargs):
    for kalit in kwargs:          
        salom = kwargs[kalit]
    for ism in args:
        print(salom, ism)
salom_ber("Ali", "Vali", "Hasan", soz="Salom")

print("_" * 30)