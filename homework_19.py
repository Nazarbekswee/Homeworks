
#T-1
year = 2026
try: 
    age = int(input("jasin neshede?>>>>"))
    print(year - age)
except:
    print("Iltimas jasdi san menen kiritin!>> ")

#T-2
try:
    son1 = int(input("1-sonni kiriting: "))
    son2 = int(input("2-sonni kiriting: "))
    print(son1 // son2)
except:
      print("Sonni nolga bo'lish mumkin emas!!!")
#T-3
mevalar=["Olma","Banan","anor","Uzum","shaftoli"]
try: 
    index = int(input("Index kiriting: "))
    print("Siz tanlagan meva:", mevalar[index]) 
except:
    print("Xotolik:Bunday index mavjud emas! 0 dan 4 gacha son kiriting.") 
#T-4
year = 2026

try:
    age = int(input("Tugilgan yilingiz: "))
    if age > year:
      print("Tug‘ilgan yil noto‘g‘ri!")
    else:
       yosh = year - age
       print("Sizning yoshingiz:", yosh)
except:
    print("Iltimos, yilni son bilan kiriting!")

#T-5
qiymatlar = ["a", "3", "4", "0", "a"]
for qiymat in qiymatlar:
   try:
       son = int(qiymat)
       natija = 100 // son
       print(f"100 // {son} = {natija}")
   except ValueError:
       print(f"'{qiymat}' - INT ga o'tkazib bo'lmaydi!")
   except ZeroDivisionError:
       print("0 - Nolga bo'lish mumkin emas!")
