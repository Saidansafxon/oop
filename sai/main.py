# 1. Car klassi yaratilsin: model va yil qabul qilsin, ma’lumot chiqaruvchi metod yozilsin.
# 2. Student klassi: ism va yosh qabul qilsin, obyekt qiymatlarini chiqaring.
# 3. Rectangle klassi: uzunlik va kenglik olsin, area() maydonni qaytarsin.
# 4. Phone klassi: model va xotira qabul qilsin, konstruktor “Telefon yaratildi” deb chiqarsin.
# 5. BankAccount klassi: balans olsin, construktor “Hisob ochildi” deb chiqarsin.
# 6. Store klassi: class atributi tax=12, obyekt atributlari nomi va mahsulotlar soni.
# 7. School klassi: class atributi country='Uzbekistan', obyekt atributlari nomi va o‘quvchilar soni.
# 8. Worker klassi: class atributi company, obyekt atributlari ism va lavozim.
# 9. Car klassi: class atributi count=0, har yangi obyekt countni +1 qilsin.
# 10. University klassi: class atributi max_students=1000, obyekt atributlari talaba nomi va yo‘nalishi.
# 11. MathOp klassi: multiply(a, b=1) metodi yozilsin.
# 12. Employee klassi: update_salary(percent=10) metodi bo‘lsin.
# 13. User klassi: ban(reason='unknown') metodi bo‘lsin.
# 14. Temperature klassi: increase(value=1) bilan harorat oshirilsin.
# 15. Calculator klassi: add(a, b=0) metodi yozilsin.
# 16. Bus klassi: class atributi max_seats=50, add_passenger(count=1) metodi yozilsin.
# 17. Restaurant klassi: class atributi service_fee=5, order(price, fee=service_fee) metodi yozilsin.
# 18. Computer klassi: class atributi default_os='Linux', obyekt os agar berilmasa default bo‘lsin.
# 19. Team klassi: class atributi max_players=11, add_player(name, role='player') metodi yozilsin.
# 20. Library klassi: class atributi default_limit=3, add_book(name, limit=default_limit) metodi bilan limit tekshirilsin.
##1
# class Car:
#     def __init__(self,model,yil):
#         self.model=model
#         self.yil=yil
#     def __str__(self):
#         return f"Mashinaning modeli {self,model}, yili {self.yil}"
# car1=Car("Jentra","2019")
# print(car1.model,car1.yil)
# #2
# class Student:
#     def __init__(self,ism,yosh):
#         self.ism=ism
#         self.yosh=yosh
# student1=Student("Saidansaf",10)
# print(student1.ism,student1.yosh)
# #3
# class Rectangle:
#      def __init__(self,uzunligi,kengligi):
#         self.uzunligi=uzunligi
#         self.kengligi=kengligi
#     def area(self):
#         return self.uzunligi*self.kengligi
# jami=Rectangle(4,5)
# print(jami.area())
# #4
# class Phone:
#     def __init__(self,model,xotira):
#         self.model=model
#         self.xotira=xotira
#     def sa(self):
#         return f'modeli {self.model}, xotirasi {self.xotira}, konstruktor telefon yaratildi'
# phone1=Phone("iphone","256gb")
# print(phone1.model,phone1.xotira)
print(sa)
#5
class Store:
    tax=12
     def __init__(self,sa1,sa2):
        self.sa1=sa1
        self.sa2=sa2
nom1 = Store("dunyo",3)
print(nom1.sa2,nom1.sa1,Store.tax)