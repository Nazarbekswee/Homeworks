#T-1
san = 2
while san < 11:
    print(san)
    san = san +1
#T-2
san = 2
while san < 21:
    print(san)
    san = san +2
#T-3
san = 1
while san <= 5:
        print(san, "ning kvadrati:", san ** 2)
        san = san + 1
#T-4
san = 10
while san >=1:
    print(san)
    san = san -1 
#T-5
while True:
    son = int(input("Son kiriting: "))
    if son > 0:
        print("Musbat son")
    elif son < 0:   
        print("Manfiy son")
    else:
        print("Dastur tugadi!")
        break
#T-6
names = ["Ali", "Vali", "Sardor", "Aziz", "Malika"]
for ism in names:
  if ism == "Sardor":
      break
  print(ism)
#T-7
numbers = [5, -3, 8, -1, 10, 4]
for son in numbers:
 if son  < 0:
    continue
 print(son)
#T-8
numbers = [10, 20, 30, 50, 40, 15]
jiyindisi = 0
for son in numbers:
    jiyindisi += son
    print(jiyindisi)
    if jiyindisi >100:  
       print("jiyindi 100 den asibti!")
       break
 #T-9
while True:
   print("1. Salom")
   print("2. Chiqish")  
   tanlov = input("Tanlang: ")
   if tanlov == "1":
      print("Salom!") 
   elif tanlov == "2":
      print("Dastur davom etmoqda!")  
   else:
      print("Nato'gri tanlov…!") 
#T-10
sonlar=[10,-5,20,0,30,-8,40]
for son in sonlar:
   if son < 0:   
       continue
   if son == 0:
       break
   print(son)
