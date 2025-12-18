# import sys
# son=int(input("son kiriting = "))
# if son>0:
#     print(son,"musbat")
# else:
#     print(son,"manfiiy")
#2- masala
# yosh=int(input("yoshingizni kiriting = "))
# if yosh >=18:
#     print(f"sizning yoshingiz {yosh}, da siz voyaga yetgansiz")
# else:
#     print(f"sizning yoshingiz {yosh} , da siz voyaga yetmagan siz!!!")
#3- masala
# juf=int(input("son yozing = "))
# if juf % 2 == 0 :
#     print(f"bu son {juf}, juft ")
# else:
#     print(f"bu son {juf}, toq ")
#4- masala
# z=int(input("1- son = "))
# x=int(input("2- son = "))
# y=int(input("3- son = "))
# if z > x > y:
#     print(f"3 ta sondan kattasi={z}")
# elif z < x > y:
#     print(f"3 ta sondan kattasi={x}")
# elif z < x < y:
#     print(f"3 ta sondan kattasi={y}")
# 5- masala
# bal= int(input("Ball ni kiriting = "))
# if bal >= 86 :
#     print(f"sizning ballingiz {bal} , JUDA ALO")
# elif bal >= 54:
#     print(f"sizning balingiz {bal} , O'RTA QONIQARLI")
# elif bal <= 53:
#     print(f"sizning balingiz {bal} , JUDA PAST QONIQARSIZ ")
# else:
#     print(f"bunaqa baxo yo'q {bal} !!!")
#6 - masala
# kun=input("Bugun haftaning nechanchi kuni = ")
# match kun:
#     case "dushanba" | "seshanba" | "chorshanba" | "juma":
#         print(f"Bugun {kun}, haftaning ish kuni")
#     case "shanba" | "yakshanba":
#         print(f"Bugun {kun} , haftaning dam olish kuni ")
#     case _ :
#         print("bunaqa kun yoq")

# matn1 = 'Abdulla'
# matn2 = "Abdulla"

# matn3 = '''Abdulla'''
# matn4 = """Abdulla"""


# print(matn1)
# print(matn2)
# print(matn3)
# print(matn4)


# soz="shohjahon"
# print(soz[0:4])
#slicing = bu kesib olmoq

# ism = "shohjahon"
# fam = "baxtiyorov"
# print(f"{fam} {ism}, sizning isim familiyangiz")







# ist=int(input("tana haroratingiz nechi? = "))
# if ist <=35 and ist >=20:
#     print(f"sizning tana haroratingiz,{ist} gradus tushib ketgan ,")
# elif ist==36:
#     print(f"sizning tana haroratingiz,{ist} gradus normal  ,")
# elif ist>36 and ist<=45:
#     print(f"sizning tana haroratingiz,{ist} gradus ko'tarilib ketgan ,")
# else:
#     print("hato harorat kiritildi")

# s=input("salom yozing= ").upper()
# print(F"{s}")


# s=input("salom yozing= ").lower()
# print(F"{s}")


# s=input("salom yozing= ").capitalize()
# print(F"{s}")
# shoh='shohjaxon,Baxtiyorov,Rustamovich'
# print(shoh.replace('shohjaxon','mrRobot',2))
# avvalgini yangisiga almashtiradi

# ism="shohjaxon"
#    012345678
# print(ism.find("x"))


# count -nechta shu soz borligini sanaydi "olma,olma,olma" == 3


# startswithe - sozni boshini tekshiradi "python"
# (py)true
# (thon)false
#
# fruits = ['apple','banana','orange']
# print("***".join(fruits))----->"***" bilan sozlarni birlashtirib beradi

# s="salom"
# print(s.isalpha())true
# s2="salom123"
# print(s.isupper())false
# s3=""
# print(s.islower())false




#
#
# text = "a,b,c,d,e"
# result = "|".join((parts := text.split(","))[::2])
# print(result)
# print(f"Parts: {parts}")

#
# text = "a-b-c-d-e"
# parts = text.split("-")
# result = parts[1:4]
# print("|".join(result))

# text = "Hello World Hello"
# result = text.replace("Hello", "Hi").replace("World", "Python")
# print(result)

# text = "  Hello World Python Programming  "
# result = (cleaned := text.strip()).upper().replace("WORLD", "JAVA").split()[1:3]
# final = "|".join(result).lower()
# print(final)
# print(f"Cleaned: '{cleaned}'")


# text1 = "Hello"
# text2 = "Hello123"
# print(text1.isalpha())
#
#
# text = "Hello World"
# result = text.swapcase()
# print(result)

# text = "Hello World Python"
# result = text.split()
# print(result)

# text = "  Python  "
# result = text.strip().upper().startswith("PYTHON")
# print

#
# text = "   Hello World   "
# result = text.strip()
# print(f"'{result}'")


#
# text = "Hello World Hello"
# result = text.find("World")
# print(result)

# words = ['Hello', 'World', 'Python']
# result = " ".join(words)
# print(result)

# text = "Hello World "
# result1 = text.endswith("World")
# result2 = text.endswith("Hello")
# print(result1, result2)


#
# text = "  Python  "
# result = (cleaned := text.strip()).upper().startswith("PYTHON") and (is_lower := cleaned.islower()) == False
# print(result, is_lower)


# text = "hello world python"
# result = text.title()
# print(result)

#
# text = "Hello World"
# result = text.replace("World", "Python")
# print(result)


# text = "Python123"
# result = (is_alnum := text.isalnum()) and not (is_digit := text.isdigit()) and not (is_alpha := text.isalpha())
# print(result, is_alnum, is_digit, is_alpha)


#
# a=int(input("a = "))
# b=int(input("b = "))
# print(f"{a}+{b}={a+b}")

# i=int(input("uzunligi = "))
# w=int(input("enini toping  = "))
# print(f"{i}*{w} = {i*w}")
#
# x=int(input("x="))
# y=int(input("y="))
# z=int(input("z="))
# print(f"{x}+{y}+{z}={x+y+z/3}")

# a=int(input("a tomoni = "))
# b=int(input("b tomoni = "))
# print(f"{2*(a+b)}")

# h=int(input("soatni kiriting = "))
# m=int(input("daqiqani kiriting = "))
# print(f"{h*60+m}")


# usd=int(input("pul miqdri ="))
# usd=usd*12500
# print(f"{sum}")


# a=int(input("a="))
# b=int(input("b="))
# print(a-b)
#
# x=int(input("son="))
# n=int(input("daraja="))
# print(f"{x**n}")

# a=int(input("a="))
# b=int(input("b="))
# print(f"{a//b}")


# a=int(input("son="))
# b=int(input("son= "))
# print(b,a)

# n=int(input("ijara= "))
# oy=int(input("oy= "))
# print(f"{n/oy}")

# d=int(input("masofa="))
# v=int(input("vaqt = "))
# print(f"{d/v}

# orin=int(input("orni = "))
# yolovchi=int(input("yolovchi = "))
# print(f"{yolovchi%orin}")

# d=int(input("100kmda necha litr yoqilgi = "))
# m=int(input("masofani kiriting = "))
# print(f"{d*m/100}")


# oylik=int(input("oylik="))
# brutto=int(input("brutto= "))
# print(f"{oylik/brutto}*(1-0.12)")

# n=int(input("necha som= "))
# kun=input("necha kun kechikdi = ")
# print(n+kun*0.001)

# m=int(input("maxsulot narxi = "))
# n=int(input("necha % chegirma = "))
# print(f"{m*n/100}")

#
# P=int(input("p="))
# r=int(input("r="))
# t=int(input("t="))
# print(f"{P*r/100*t}")

# 9. Ovqat retsepti miqdorini oshirish
# base_qty = float(input("Base ingredient miqdorini grammda kiriting (4 kishi uchun): "))
# people = int(input("Nechta kishi uchun hisoblash kerak? "))
#
# per_person = base_qty / 4
# needed = per_person * people
#
# print(f"{people} kishi uchun kerakli ingredient miqdori: {needed} gramm")
#
#
# # 10. Choyxona choyi uchun tip
# bill = float(input("Hisob-kitob summasini kiriting (so'mda): "))
#
# tip = bill * 0.10
# total = bill + tip
#
# print(f"Jami summa (10% tip qo‘shilganda): {total} so‘m")
#
# sh=input("Harid turi = ").lower().strip()
# match sh:
#     case  "iphone"| "noutbook" | "samsung"| "realme"|"infinix"|"redmi":
#         print("sizga 50% chegirma")
#     case _:
#         print("siz uchun kelishilgan holda ")




# ins=input("instagram username kiriting = ")
# input("y/n = ")
# match ins:
#     case "shohjahon"|"sirojbek"|"malohat"|"egobee":
#         print(f"Password = {ins}1234")
#     case _:
#         print(f"natija = PAROL TOPILMADI ")



# eg="python"
# print(eg.startswith("py"))


# vir=input("auto/mexanik = ")
# ism=input("ismingiz=")
# input("y/n = ")
# match vir:
#     case 'auto':
#         print("siz tayyorsiz")
#     case "mxanik":
#         print("1daqiqa kuting")
#     case _:
#         print("virus yoq ")





# import math
# sqrt - ildizi kvadrat ildizi
# pow - daraja x sonni y ga oshiradi

# print(math.pow(2,10))

# print(math.sqrt(16))

# s=int(input("1- sonni kiriting = "))
# s2=int(input("2- sonni kiriting = "))
# operator=input("operator = ")
# if operator=="+":
#     print(f"YIGINDI : {s+s2}")
# elif operator=="-":
#     print(f"AYIRMA : {s-s2}")
# elif operator=="*":
#     print(f"KOPAYTMA : {s*s2}")
# elif operator=="/":
#     print(f"BOLINMA : {s/s2}")
# elif operator=="%":
#     print(f"QOLDIQI : {s%s2}")
# elif operator=="**":
#     print(f"DARAJASI : {s**s2}")
# elif operator=="//":
#     print(f"QOLDIQSIZ BOLISH : {s//s2}")
# else:
#     print("ERROR")

# print(x:=5)

#
# if (n := int(input("Son kiriting: ")) % 2 == 0 ):
#     print("juft")
# else:
#     print(f"toq")


#
# if (s := input("So‘z kiriting: ")) and len(s) > 5:
#     print(f"So‘z uzun: {s}")



# if "salom" in (matn := input("Matinni Kiriting: ")).lower():
#     print(matn.capitalize())




# if (n := int(input("Son kiriting: "))) > 0:
#     print(f"Musbat son: {n**2}")



# if (n := int(input("yosh kiriting: "))) >= 18:
#     print(f"SIZ VOYAGA YETGANSIZ kirish mumkin  : {n}")
# else:
#     print(f"SIZ VOYAGA YETMAGANSIZ kirish mumkin emas  : {n}")


# a=input("Pasword ? = ")
# match a:
#     case "hello"| "world"|"1234":
#         print("succes")
#     case _:
#         print("fail")



# import random
# comp=random.choice("12345678910")
# cheat =input("cheat kodi yoki / entr  = ").strip().lower()
# if cheat=="shoh":
#     print(f"CHEAT ishladi sirli javob {comp}")
# user = input("taxmin soningizi yazing (1,2,3,4,5,6,7,8,9,10)= ").strip()
# if user == comp:
#     print("tabriklayman togri topdingiz 😎😎👍")
# else:
#     print("afsus",comp)











# kun = input("kunni kiriting masalan (dushanba , seshanba ... ) : ").lower().strip()
#
# oddiy_kunlar = ["dushanba", "seshanba", "chorshanba", "payshanba", "juma"]
# d_kun = ["shanba", "yakshanba"]
#
#
# oddiy_kun = 47
# stakan_narxi = 22000
# oddiy_daromad = oddiy_kun * stakan_narxi
#
# if kun in oddiy_kunlar:
#     daromad = oddiy_daromad
# elif kun in oddiy_kunlar:
#     daromad = int(oddiy_daromad*1.5)
# else:
#     print("Qiymat xato kiritadi")
#     daromad = None
# if daromad is not None:
#     print(f"Bugun {kun.capitalize()}kuni , tushgan pul :  {daromad:,} som ")

# ism=input("ismingizni kiriting : ")
# qadam = int(input("bugun qancha qadam tahladingiz : "))
# qadam_uzunligi = 0.7
# masofa = qadam * qadam_uzunligi
# print(f"Assaalom alaykum hurmatli {ism} , siz bugun {qadam} qadam yurdingiz , bu {masofa:.3f}metrga teng !")



# soat=int(input("necha soat = "))
# lamp=int(input("necha lampa = "))
# lampa=lamp*60
# kvv= lamp * soat
# print(f"siz bugun svetni {soat} soat yoqib qoydingiz {lamp} ta lampochka ni ; kunlik energiya sarfi : {kvv * 1000} Vaat")

# tort masalasi
# tort =int(input("qancha tort ? = "))
# un = 450
# tuxum = 5
# shakar = 250
#
# print(f"sizga {tort}, ta tort uchun {un*tort} gramm un kerak , {tuxum*tort } dona tuxum , {shakar *tort} gram shakar  masalliq kerak boladi  ")

#
# semizlik= int(input("vazningiz nechi kg ? = "))
#
#
# if semizlik >= 18.5 and semizlik <= 25:
#     print("vazningiz ideal , normal vazn ")
# elif semizlik >=26 and semizlik <= 30 :
#     print("ortiqcha vazin mavjud")
# elif semizlik < 30 :
#     print("siz da semizlik muammosi bor  ")
# else:
#     print(f"vazningiz {semizlik} ekan ")



# # 8-masala
# boshburchak = 0
# birinchi_burish = 30
# ikkinchi_burilish = 75
#
# yakun_burchak = (boshburchak + birinchi_burish + ikkinchi_burilish) % 360
#
# print("Robotning oxirgi burchagi:", yakun_burchak, "daraja")
#








# 100- masala



# n=int(input("nechanchi yil ? = "))
# if n%4 == 0 and n%100 != 0 and n%400 == 0:
#     print(f"bu {n}, - yil kabisa yili")
# else:
#     print(f"bu {n}, - yil kabisa yili emass!!!!")


# 2-m
# j=int(input("jihozlar miqdori = "))
# f=int(input("foydalanish vaqti = "))
# if j<5<8:
#     print("tejamkor")
# elif j<5>=8:
#     print("ortacha istemol")
# elif j>=5<8:
#     print("kop istemol")
# elif j>5>8:
#     print("haddan tashqari istemol ")
# else:
#     print("hato ")

# 3-m
# qax=int(input("qahfangizning qancha darajada iissiqligini kiriting(60,30) = "))
# if qax==60:
#     print("ogox boling qahfangiz juda issiq")
# elif qax<49:
#     print("ideal")
# elif qax >30 :
#     print("qahfangiznsovub qolgan")
# else:
#     print("qaxfangiz isssiqmi ?")

# 4-m
# tel=int(input("iltimos telefoningiz zaryadini kiriting = "))
# if tel<=100 :
#     print("telefoningiz  zaryadi yetarli ")
# elif tel>=60:
#     print("telefoningiz zaryadi normal")
# elif tel>=20:
#     print("telefonni zudlik bilan zaryadlang")
# else:
#     print("telefonning zaryadi yaxshi ")

# 5-m
# raqam=int(input("telefoningizning boshidagi qodni kiriting = "))
# if  raqam == 99891:
#     print("BELINE")
# elif raqam == 99894:
#     print("UCELL")
# elif raqam == 99897:
#     print("MOBIUZ")
# elif raqam == 99898:
#     print(" PERFECTUM")
# elif raqam == 99833:
#     print(" HUMANS")
# else:
#     print(f"{raqam} raqam topilmadidann ")

# 6-m
# email = input("Email manzilingizni kiriting: ")
#
# if '@' in email:
#     print(" Email dogri.")
# else:
#     print("Email notogri")



# 7-m
# ball=int(input("balingiz nechi = "))
# if ball<56:
#     print(f"siz olgan abll{ball}, - bu juda kam qoniqarsiz ")
# elif ball >56 and ball<70:
#     print("qoniqarli")
# elif ball>71 and ball<85:
#     print("ALO")
# else:
#     print("ball notogri kiritilgan ")

# 8-m
# yosh=int(input("yoshingiz nechi = "))
# if yosh <= 7:
#     print("bepul")
# elif yosh >= 8 and yosh <= 18:
#     print(f"sizning yoshingiz  {yosh} da siz uchun 5000 som )
# elif yosh >= 19 and yosh<= 60:
#     print(f"sizning yoshingiz  {yosh} da siz uchun 10000 som ")
# else :
#     print("7000 som ")


 # 9-m
# satr=input("matn kiriting = ")
# print(satr.startswith(" "))


# 10-m
# raqam=input("qarta raqamingiz ni kiriting = ")
# if len(raqam)==16 and raqam.isdigit():
#     print(f"karta raqam {raqam } , togri ")
# else:
#     print(f"karta raqam- {raqam} notogri")

# 11-m
#
# narx=int(input("narxni kiriting = "))
# if narx <50000:
#     print("chegirma yoq ")
# elif narx >=50000 and narx <100000 :
#     print("5 % chegirma ")
# elif narx >100000 and narx <200000:
#     print("")

# ishqilib if elsela


# harorat=float(input("haroratni kiriting = "))
# if harorat<50:
#     if harorat > 30 :
#         print("yengil kiyim kiying ")
#     elif  15 <harorat <30:
#         print("yengil qurtka kiying ")
#     else:
#         print("issiq kiyim kiying ")
# else:
#     print("havo juda sovuq ")



# yosh=int(input("yoshingiz nechi = "))
# if yosh >= 0 and yosh <=6 :
#     print("bepul")
# elif yosh >=7 and  yosh <=18:
#     print("5000 som")
# elif yosh >=19 and yosh <= 60:
#     print("10000 som")
# elif yosh >61 :
#     print("3000 som")
# else:
#     print("notogri qiymatni yoki soralgan imtiyozni bajarmadingiz ")

#
# son=int(input("sonni kiriting = "))
# if son % 2 == 0 and son % 3 != 0:
#     print(f"bu {son} , - juft son ")
# elif son % 3 == 0 and  son % 2 != 0:
#     print(f"bu {son} , - toq son ")
# else:
#     print(f"bu {son}, hato")




#
# pasword=input("parolni kiriting = ").lower().strip()
# if pasword == "admin123":
#     print("SUCCESFUL")
# else:
#     print("FAILED")


# internet=int(input("internet tezligi qancha = "))
# if internet <= 50 :
#     print("internet tezligi yaxshi ")
# elif internet <= 49 and internet >20:
#     print("ortacha ")
# elif internet <20:
#     print("sekin")
# else:
#     print("notogri trafik")

# uy=int(input("uygacha masofa = "))
# if uy == 1:
#     print("piyoda boring")
# elif uy >1 and uy <5:
#     print("velosipedda boring")
# elif uy >5:
#     print("mashina kerak")



# tel=int(input("telefon batareyasini kiriting = "))
# if tel >= 100 and tel >= 90 :
#     print(f"sizning zaryadingiz {tel}, % ekan bu kopga yetadi")
# elif tel <90 and tel >=60:
#     print(f"zaryadingiz {tel}, % ekan bu normal")
# elif tel <20:
#     print("zaryad kam")


# sot=int(input("soat nechi = "))
# if sot>= 6 or sot <= 12 :
#     print("XAYIRLI TONG ")
# elif sot >=13 or sot <=18:
#     print("XAYIRLI KUN ")
# elif sot >=19 or sot <= 23 :
#     print("hayirli kech ")
# elif sot == 0 or sot ==5:
#     print("tungi salom ")
# else:
#     print("notogri kiritish")


# balans=int(input("balansingiz miqdori = "))
# if balans < 0 :
#     print("hisobingizda qarzdorlik bor ")
# elif balans < 100000:
#     print("kam balans")
# elif balans >100000:
#     print("balans yaxshi ")
# else:
#     print("notogri balans miqdori")


# kun=int(input("hohlagan 1dan 7gacha son = "))
# match kun:
#     case 1 :
#         print("bugun dushanba")
#     case 2 :
#         print("bugun seshanba")
#     case 3 :
#         print("bugun chorshanba")
#     case 4 :
#         print("bugun payshanba")
#     case 5 :
#         print("bugun juma ")
#     case 6 :
#         print("bugun shanba ")
#     case 7 :
#         print("bugun yakshanba ")
#     case _:
#         print("notogri hafta juni")


# bal=int(input("imtixondan necha ball oldingiz = "))
# if bal >60:
#     print("otdi")
# else:
#     print("otmadi")



# narx=int(input("maxsulot narxini kiritng = "))
# if narx>100000:
#     print("15% soliq qoshildi")
# else:
#     print("10% soliq qoshildi")


# son1=int(input("1-sonni kiriting = "))
# son2=int(input("2-sonni kiriting = "))
# son3=int(input("3-sonni kiriting = "))
# if son1>son2>son3:
#     print(son1)
# elif son2>son3>son1:
#     print(son2)
# elif son3>son1>son2:
#     print(son3)
# else:
#     print("xato urinish")

# maxsulot=int(input("maxsulot narxi= "))
# if maxsulot >500000:
#     print("10% chegirma ")
# else:
#     print("chegirma yoq")

# kun=int(input("hafta kunini kiriting = "))
# if kun>=1 and kun<=5 :
#     print("ish kuni ")
# elif kun == 6 and kun == 7 :
#     print("dam olish kuni ")
# else:
#     print("hato qiymat")


# yosh = int(input("yoshimgiz= "))
# daromad=int(input("daromadingiz = "))
# if yosh >21 and daromad > 3 :
#     print("qridit beriladi ")
# else:
#     print("oylab koramiz ")


# erkak=int(input("erkak yoshi  = "))
# ayol=int(input("ayol yoshi = "))
# if erkak>60 and ayol >55:
#     print(f"erkak yoshi {erkak}ekan pensiyaga chiqgan ayol yoshi {ayol} pensiyaga chiqgan ")
# elif erkak>60 and ayol<55:
#     print(f"erkak{erkak}, yoshda ekan , ayol yoshi {ayol} pensiyaga chiqmagan")
# elif erkak<60 and ayol<55:
#     print("erkak pensiyaga chiqmagan ayol ham chiqmagan ")
#
# else:
#     print("ayol va erkak yoshi hato kiritilgan")


#
# bal=int(input("talaba bali qancha = "))
# if bal >85:
#     print("stipenduya oladi ")
# else:
#     print("stipendiya berilmaydi")


#
# signal=int(input("signal kuchi qancha dbm = "))
# if signal >=-50:
#     print("alo")
# elif signal <=70 and signal > -50:
#     print("ortacha ")
# elif signal <-70:
#     print("yomon")

# 50 masala
# sum=int(input("xarid summasini kiriting = "))
# if sum > 0 :
#     if sum <50000:
#         print(f"xarid summasi {sum} , chegirma yoq ")
#     elif sum <100000:
#         print(f"xarid summasi {sum} , 5% chegirma  ")
#     elif sum <200000:
#         print(f"xarid summasi {sum} , 10% chegirma  ")
#     else:
#         print(f" xarid summasi {sum} ,  15% chegirma  ")
# else:
#     print("bunaqa summa uchun chegirma mavjud emas!!")


# 2-m
# chiroq=input("svetafor rangi : ").lower().strip()
# if chiroq == "qizil":
#     print(f"svetafor rangi {chiroq} , - toxtang ")
# elif chiroq == "sariq":
#     print(f"svetafor rangi {chiroq} , - shoshilmang tayyor boling ")
# elif chiroq == "yashil":
#     print(f"svetafor rangi {chiroq} , - yurishingiz mumkin ")
# else:
#     print("svetaforda bunaqa rang mavjud emas !!!! ")

# 3- m
# soat=float(input("dori ichish vaqtni kiriting(6 /11/12/17/18/23/0/5/) = "))
# match soat:
#     case 6 | 11 :
#         print("ertalabgi dori ")
#     case 12 | 17 :
#         print("kunduzgi dori")
#     case 18 | 23 :
#         print("kechki dori ")
#     case 0 | 5 :
#         print("hozi dori ichish shart emas ")
#     case _:
#         print("soatni hato kirtdingiz ")

# 4-m
# harorat=int(input("haroratni kiriting = "))
# if harorat > -30:
#     if harorat <= 15 and harorat >0:
#         print(f"{harorat} , havo harorati jaket jiying ")
#     elif harorat > 15 and harorat <25 :
#         print(f"havo harorati {harorat} , futbolka yetarli  ")
#     elif harorat <= 25 :
#         print(f"havo harorati {harorat}, yengil kiyim , soyabon oling. ")
#     else:
#         print(f" havo harorati {harorat}, bunaqa gradusda yashash imkonsiz")
# else:
#     print(f"harorat {harorat}, bunaqa sovuqda yashash imkonsiz ")

# 5-m
# sinf=int(input("nechanchi sinif ssiz(1/2/3/4/5/6/7/8/9/) = "))
# ogirlik=int(input("sumkangiz ogirligini kiriting = "))
# if sinf >1 and sinf < 5 and ogirlik >1 and ogirlik < 5 :
#     print(f"siz {sinf}- sinf siz sumkangiz ogirligi {ogirlik} , ogir kamaytiring")
# elif sinf >5 and sinf <= 9 and ogirlik >4:
#     print(f"siz {sinf}- sinf siz sumkangiz ogirligi {ogirlik} , ogir kamaytiring")
# else:
#     print("Normal")

# 6-m
# yosh=int(input("bemor yoshi = "))
# holat=input("bemor holati (ogir/oddiy) = ")
# if holat == "ogir":
#     print("zudlik bilan")
# elif holat == "oddiy" and yosh <70:
#     print("1 soat ichida ")
# else:
#     print("3 soat ichida ")

# 7-masala
# kun = input("Kun nomini kiriting (masalan: Dushanba, Seshanba...): ").lower()
# masofa = float(input("Masofani kiriting (km): "))
#
# ish_kuni = ['dushanba', 'seshanba', 'chorshanba', 'payshanba', 'juma']
# dam_kuni = ['shanba', 'yakshanba']
#
# if kun in dam_kuni:
#     if masofa > 10:
#         print("Bugun dam olish kuni!")
#         print(f"Summa: {(3600 * masofa) * 0.9} Sizga masofa 10 kmdan oshganligi sababli 10% chegirma beriladi.")
#     else:
#         print("Bugun dam olish kuni!")
#         print(f"Summa: {3600 * masofa} so'm.")
# elif kun in ish_kuni:
#     if masofa > 10:
#         print("Bugun ish kuni!")
#         print(f"Summa: {(3000 * masofa) * 0.9} so'm. Sizga masofa 10 kmdan oshganligi sababli 10% chegirma beriladi.")
#     else:
#         print("Bugun ish kuni!")
#         print(f"Summa: {3000 * masofa} so'm.")
# else:
#     print("Qiymat xato kiritildi!")


# 8-m
# harorat=int(input("haroratni kiriting = "))
# extimol=float(input("yomgir yogish extimoli = "))
# if harorat <65 and extimol>0:
#     if extimol >= 70:
#         print("uyda qoling")
#     elif harorat < 5:
#         print("juda sovuq sayir qilish tavsiya etilmaydi ")
#     else:
#         print("ajoyib kun sayirga boring")
# else:
#     print("xato xarorat")

# 9-m
# oy_daromad=int(input("oylik daromadni kiriting = "))
# xarajat=int(input("xarajatni kiriting = "))
# if xarajat>oy_daromad:
#     print("Xavfli! Xarajatlarni kamaytiring")
# elif xarajat == oy_daromad:
#     print("aynan yetarli")
# else:
#     print("Ajoyib! Tejamkorlik qilyapsiz” deb chiqaring.")


# 10-m
# turi=input("velosiped (shaxar/sport):")
# soat=int(input("necha soat = "))
# shaxar=10000
# sport=15000
# if turi == "shaxar":
#     print(f"{shaxar*soat}---> umumiy narx")
# elif turi == "sport":
#     print(f"{sport*soat}---> umumiy narx")
# elif soat >3 and turi == "shaxar" :
#     print(f"{shaxar*soat*0.9}---> umumiy narx va yena 10% bchegirma ")
# elif soat >5 and turi == "shaxar":
#     print(f"{shaxar*soat*0.8}---> umumiy narx va yena 20% chegirma ")
# else:
#     print("notogri kiritildi!!!")

# 11-m
# ogirlik=float(input("meva ogirligini kiriting = "))
# korinishi=input("meva korinishi (yaxshi/yomon)  ; ")
# if korinishi == "yomon":
#     print("past sifat ")
# elif ogirlik <100 :
#     print("rad etiladi")
# elif ogirlik >= 200 :
#     print("premium")
# else:
#     print("standart")
# 12-m
# summa=int(input('harid summasini kirting = '))
# hozir_soat=int(input("hozirgi soatni kiriting(0-23) = "))
# if summa>= 100000 and 18<= hozir_soat<=22 :
#     print("15% chegirma ")
# elif summa >= 50000 and 10 <= hozir_soat<=18 :
#     print("10% chegirma ")
# else:
#     print("chegirma yoq ")

# 13-m
# turi=input("kitob turi (ilmiy/badiy) : ").lower().strip()
# kunlar_soni=int(input("necha kun = "))
# kun=2000
# if turi == "ilmiy":
#     print(f" kitob turi {turi} ,sizga {kunlar_soni*kun} ---> umumiy narx")
# elif turi == "badiy":
#     print(f"kitob turi {turi}, sizga umumiy narx --->{kunlar_soni*1000} ")
# elif kunlar_soni>14 :
#     print(f"{kunlar_soni*2000*0.7}---> umumiy narx va 30% chegirma")
# elif kunlar_soni>7:
#     print(f"{kunlar_soni*2000*0.8}---> umumiy narx va 20% chegirma")
# else:
#     print("xato")

# 14-m
# m_turi=input("mashq turi (kardio/ogirlik) = ").lower().strip()
# tajriba=int(input("necha yil tajribangiz bor = "))
#
# if m_turi == "kardio" and tajriba <1:
#     print("20 daqiqa yengil")
# elif m_turi == "ogirlik" and tajriba >=2:
#     print("60 daqiqa intensiv")
# else:
#     print("30 daqiqa ortacha ")

# 15-m
# das_nom=input("dastur nomini kiriting (yangiliklar / serial); ").lower().strip()
# hoz_soat=int(input("hozir soat nechi = "))
# if das_nom == "yangiliklar" and 18<= hoz_soat <= 20 :
#     print("tomosha qiling ")
# elif das_nom == "serial" and 20<= hoz_soat <= 22 :
#     print("qayta koring")
# else:
#     print("boshqa korsatuv tanlang")


# 16-m
# turi=input("skuter turini tanlang (elektr/oddiy) = ")
# masofa=int(input("masofani kiriting = "))
# km=2000
# if turi == "elektr":
#     print(f"sizning tanlov {turi}, puli = {masofa*km}, ")
# elif masofa >= 10 :
#     print(f"sizing tanlov {turi}, umumiy narx = {masofa*km*0.85}, ")
# else:
#     print(f"sizing tanlov {turi}, puli = {masofa*1000}, ")
#
# 30-m
# turi=input("bolalar/kattalar = ").lower()
#
# if turi == "bolalar":
#     print("2kun")
# olcham=input("olcham S/M ; ").lower()
# if olcham == "S/M":
#     print("4kun")
# else:
#     print("6kun")


# 31-m
#
# meva=input("(meva ) ha/yoq = ")
# shokolad=input("(shokolad ) ha/yoq = ")
# qavat=input("(qavat ) ha/yoq = ")
# narx=100000
# if meva == "ha":
#     print(f"{narx+20000} umumiy narx")
# elif shokolad == "ha":
#     print(f"{narx+30000} umumiy narx")
# elif qavat == "ha":
#     print(f"{narx+50000} umumiy narx")
# else:
#     print(f"{narx} =  umumiy narx")


# 32-m
# mato=input("mato turi(paxta/sintetik/ = ")
# daraja=input("ifloslik daraja (yengil /ogir) = ")
# if mato == "paxta" and daraja == "yengil":
#     print("Rejim 1")
# elif mato == "sintetik" and daraja == "ogir":
#     print("Rejim 3")
# else:
#     print("Rejim 2")

# 33-m
# kitob=input("kitob nomi = ")
# if kitob.startswith("sir") and kitob.startswith("jinoyat"):
#     print("Detektiv")
# elif kitob.startswith("romantik") and kitob.startswith("sevgi"):
#     print("Romantik")
# elif kitob.startswith("kelajak") and kitob.startswith("kosmas"):
#     print("fantastik")
# else:
#     print("boshqa")


# 34-m
# chipta=input("chipta turi (vip/oddiy) = ")
# yosh=int(input("yoshingiz = "))
# if chipta == "vip" and yosh >60 :
#     print("50000 som ")
# elif chipta == "oddiy" and yosh <18 :
#     print("20 000 som")
# else:
#     print("30 000 som ")

# 35-m my best code
# kuni=input(" hafta kunini kiriting : ").lower().strip()
# dv=("dushanba", "seshanba", "chorshanba", "payshanba","juma",)
# soat=int(input("soat = "))
# if kuni in dv and 9<=soat<=18:
#     print("ochiq")
# elif kuni == "shanba" and kuni == "yakshanba" and 10<=soat<=16 :
#     print("ochiq")
# else:
#     print("yopiq")

# 36 -m
# turi=input("osimlik turi(gul/daraxt) = ")
# fasl=input("fasil = ")
# if turi == "gul" and fasl == "baxor":
#     print("Haftada 3 marta sugoring")
# elif turi == "daraxt" and fasl == "yoz":
#     print("har kun sugoring ")
# elif turi == "gul" and fasl == "qish":
#     print("haftada 1 marta sugoring")
# else:
#     print("haftada 2 martasugoring ")
# 37-m
# budjet=int(input("budjetingiz = "))
# vip=input("VIP --> kerakmi ? (ha/yoq) = ")
# if budjet >100000 and vip == "ha":
#     print("1- qator vip")
# elif budjet >100000 and vip == "yoq":
#     print("1- qator oddiy")
# elif budjet <= 100000 and vip == "yoq":
#     print("orta qator")
# else:
#     print("orqa qator ")

# 38-m
# xotira=int(input("telefoningiz ning band xotirasi ----> "))
# if xotira>= 95:
#     print("xotira tola tozalash kerak")
# elif 80<=xotira< 95:
#     print("xotira kam qoldi ")
# elif xotira >= 50 :
#     print("xotira yetarli")
# else:
#     print("xotira bosh")
# 39-m
# bal=int(input('umumiy bal = '))
# if bal >= 90 :
#     print("ustoz")
# elif bal >=70 :
#     print("malakali")
# elif bal>=50 :
#     print("orta")
# else:
#     print("boshlangich")

# 40-m

# ball=int(input("talabaning umumiy balli= "))
# if ball >= 90 :
#     print("5 baxo")
# elif ball >=71 :
#     print("4 baxo")
# elif ball >=60 :
#     print("3 baxo")
# else:
#     print("ball yetarli emas")

# 41-m
# yosh=int(input("yoshingizni kiriting = "))
# if yosh>0 and yosh <= 7 :
#     print("bepul")
# elif yosh >= 45 :
#     print("chegirma 3000")
# else;
#     print("7000 som")
# 42-m
# oy=int(input("oy raqamini kirirting = "))
# if oy == 1 or oy == 12 or oy == 2 :
#     print("qish")
# elif oy == 3 or oy == 4 or oy == 5 :
#     print("baxor")
# elif oy == 6 or oy == 7 or oy == 8 :
#     print("yoz")
# else:
#     print("kuz")
# 43-m
# model=input("telefoningiz modeli : ")
# holat=input("holati (yangi/ishlatilgan) = ")
# if model == "ipxone" and holat == "yangi":
#     print('1200 $')
# elif model == "ipxone" and holat == "ishlatilgan":
#     print("800 $")
# elif model == "samsung" and holat == "yangi":
#     print("900 $")
# elif model == "samsung" and holat == "ishlatilgan":
#     print("600 $")
# else:
#     print("narx kelishilgan holda")

# 44-m
# yosh=int(input("yoshingiz = "))
# bal=int(input("ball = "))
# if yosh >=6 and bal >= 70 :
#     print(" qabul qilindi")
# else:
#     print("qabul qilinmadi")
# 45-m
# tezlik=int(input("internet tezligi= "))
# if tezlik<5 :
#     print("juda sekin")
# elif 5<= tezlik <20 :
#     print("ortacha")
# elif 20<= tezlik <100 :
#     print("tez")
# elif tezlik >100 :
#     print("juda tez")
# else:
#     print("xatolik")

# 46-m
# vaqt=input("bosh vaqt (kam/kop/ortacha) = ")
# joy=input(" joy (kam/kop/ortacha) = ")
# if vaqt == "kam" and  joy == "kam" :
#     print("baliq")
# elif vaqt == "kop" and joy == "kop" :
#     print("it")
# else:
#     print("mushuk")
# 47-m
# yosh=int(input("yoshni kirting = "))
# tajriba=int(input("tajribangiz necha yil = "))
# daraja=input("ingliz tili darajangiz(boshlangich/orta/yaxshi)  = ")
# if yosh >= 22 and tajriba >= 2 and daraja == (daraja== "orta" and daraja == "boshlangich"and daraja == "yaxshi"):
#     print("qabul qilindi ")
# else:
#     print("qabul qilindi ")
#48-m
# yil=int(input("yil kiriting = "))
# if yil % 4 == 0 and yil % 100 != 0 or yil % 400 == 0:
#     print("kabisa yil")
# else:
#     print("kabisa yili emas")

# 49-m
# daromad=int(input("oylik daromad = "))
# if daromad <= 1 :
#     print(" 0 %")
# elif daromad <= 3 :
#     print(" 10 %")
# else:
#     print(" 20 %")

# 50-m
# yosh=int(input("yoshingiz = "))
# maxsulot=input(" mahsulot turi (oziq-ovqat/kiyim/texnika) = ")
# if maxsulot == "oziq-ovqat" :
#     print("chegirma yoq ")
# elif yosh <12 :
#     print("20 % chegirma")
# elif yosh > 60 :
#     print("15 % chegirma")
# else:
#     print("chegirma mavjud emas ")

# 200 masala
#
# yosh=int(input("yoshingizni kiriting = "))
# if yosh >5 and yosh < 10 :
#     print("bolalar velosipedi")
# elif yosh > 11 and yosh <17 :
#     print("sport velosipedi ")
# elif yosh >18 :
#     print("shaxar velosipedi ")
# else:
#     print("xatolik")
# 52-m
# holat=input("issiq/bsohqa = ")
# vaqt=input("qaysi vaqt tush/boshqa = ")
# if holat == "issiq" and vaqt =="tush":
#     print("tavsiya qilinadi ")
# else:
#     print("keyinroq")
#
# 53-m
# budjet=input("budjet kop/kam = ")
# obhavo=input("ob havo  yaxshi/boshqa =")
# masofa=input(" masofa yaqin/uzoq = ")
# if budjet == "kam":
#     print("mahalliy")
# elif obhavo == "yaxshi" and masofa == "yaqin":
#     print("tog")
# else:
#     print("plyaj")
# 54-m
# tandir=input("tandir turi elektr/gaz = ")
# vaqt=int(input("vaqt ni kiriting = "))
# if tandir == "elektr" and vaqt <30 :
#     print("180°C")
# elif tandir == "gaz" and vaqt >= 30:
#     print("200°C")
# else:
#     print("160°C")

# 55-m
# daraja=input("bakalavr/magistr")
# baxo=int(input("baxoni kiriting = "))
# if daraja == "bakalavr" and baxo >=85:
#     print("beriladi")
# elif daraja == "magistr" and baxo >= 90:
#     print("beriladi ")
# else:
#     prinr("berilmaydi")

# 56-m
# osimlik=input("osimlik turi daraxt/gul = ")
# tuproq=input("tuproq turi qumloq/loy = ")
# if osimlik == "gul" and tuproq == "qumloq":
#     print("har 2 kunda sugoring ")
# elif osimlik == "daraxt" and tuproq == "loy":
#     print("haftada 1 marta sugoring ")
# else:
#     print("har 3 kunda sugoring")
# 57-m
# xizmat_turi=input("xizmat turi tamirlash/ornatish = ")
# soat_narxi=("tamirlash=50000",
# "ornatish=30000")
#
# ish_vaqti = int(input("ish vaqti = "))
# if xizmat_turi== "tamirlash" and ish_vaqti==1:
#     print(f"{ish_vaqti *xizmat_turi}")
# elif xizmat_turi=="ornatish" and ish_vaqti==1:
#     print("30 000 ")
# umumiy_narx = ish_vaqti*soat_narxi
# print(umumiy_narx)
# 58-m
# ichimlik=input("ichimlik turi kofe/choy=")
# dona=int(input("necha dona = "))
# kofe=15000
# if ichimlik =="kofe"and dona > kofe :
#     print(f"{dona*kofe}->> som")
# umumiy=kofe*dona
# if dona >5 :
#     print(f"{dona*kofe*0.9}->> som")
# else:
#     print("5000 som ")


# 59-m
# turi=input("mashina turi piyoda/velosiped/mashina = ")
# masofa=int(input("masofani kiriting necha metr = "))
# if turi == "piyoda" :
#     print(f"{12*masofa} shuncha daqiqada")
# elif turi == "velosiped" :
#     print(f"{4*masofa} shuncha daqiqada")
# else:
#     print(f"{2*masofa} shuncha daqiqada")
# 60-m
# batareya=int(input("batareya necha % = "))
# vaqti=int(input("foydalanish vaqti = "))
# if batareya< 20 and vaqt >1:
#     print("zudlik bilan zaryadlang ")
# elif batareya <50 and vaqt < 1 :
#     print("tezroq zaryadlang")
# else:
#     print("yaxshi holat")
# 61-m
# mijoz=input("mijoz turi yangi/doimiy = ")
# xarid=int(input('xarid summasini kiriting = '))
# if mijoz == "doimiy" and xarid >=50000 :
#     print("5000 som bonus ")
# elif mijoz == "yangi" and xarid > 100000 :
#     print("3000 som bonus ")
# else:
#     print("bonus yoq ")

#
# 62-m
#
# harorat=int(input("haroratni kiriting = "))
# extimol=int(input("yomgir yogish extimoli = "))
# if harorat <5 :
#     print("issiq kiyining ")
# elif extimol>= 70 :
#     print("soyabon oling ")
# elif harorat <25  and extimol <30 :
#     print("yengil kiyining ")
# else:
#     print("havo normal")

#
# 63-m
# bal=int(input("balingizni kiriting = "))
# kvota=input("kvota bor/yoq = ")
# if bal>= 90 and kvota =="bor":
#     print("qabul qilindi ")
# elif bal >= 70 and bal <= 89 and kvota == "yoq":
#     print("navbat kuting ")
# else:
#     print("qabul qilinmadi ")
# 64-m
# sozlar_soni = int(input("So‘zlar sonini kiriting: "))
# daraja = input("Darajani kiriting (boshlang‘ich/malaka): ").lower()
#
# if sozlar_soni < 5:
#     natija = "Tushunarsiz so‘rov"
# elif 5 <= sozlar_soni <= 15 and daraja == "boshlang‘ich":
#     natija = "Soddaroq tilda tushuntirildi"
# elif sozlar_soni > 15 and daraja == "malaka":
#     natija = "Batafsil ilmiy javob"
# else:
#     natija = "Umumiy javob"
#
# print(natija)

# 65-m
# osimlik=input("osimlik turi (kaktus) = ")
# yomgir=int(input("ertangi yomgor extimoli = "))
# namlik=int(input("namlik necha % = "))
# if osimlik == "kaktus" :
#     print("sugormang ")
# elif namlik < 30 and yomgir < 60 :
#     print("sugoring")
# elif namlik < 30 and yomgir >= 60 :
#     print("kechiktiring ")
# else:
#     print("hozir sugorish shart emas")
# 66-m
# jihoz=input("jihoz turi yuqori quvvat/past quvvat=  ")
# soat=int(input("hozirgi soatni kiriting = "))
# if jihoz == "past quvvat" :
#     print("har doim ishlashi mumkin")
# else:
#     print("yuqori quvvat")
# if 9<= soat<= 17 :
#     print("ishlatish mumkin")
# else:
#     print("ishlatish tavsiya etilmaydi ")
# 67-m
# mahsulot=input("mahsulot  turi  = ")
# mijoz=input("mijoz turi premium/oddi =")
# if mahsulot == "dori" and mijoz == "premium" :
#     print("1 soat ichida ")
# elif mahsulot  == "oziq-ovqat" :
#     print("3 soat ichida")
# else:
#     print("24 soat ichida")

# 68-m
# stres=int(input("psihologik holat 0/10 = "))
# ijobiy=int(input("ijobiy kayfiyat 0/10 = "))
# ijtimoiy=int(input("ijtimoiy kayfiyat 0/10 = "))
# if stres <4 and ijobiy >= 7 and ijtimoiy >= 6 :
#     print("soglom psihologik holat")
# elif stres < 4 :
#     print("mutahasisdan maslahat oling ")
# else:
#     print("ortacha holat , diqqat bilan kuzatish kerask ")

#69-m
# jins = input("Jinsingizni kiriting (erkak yoki ayol): ").lower()
# yosh = input("Yoshni kiriting: ")
#
# if jins == "ayol" and yosh.isdigit():
#     age = int(yosh)
#     n_y = age - 55
#     if 0 < age <= 120:
#         if age >= 55:
#             if n_y == 0:
#                 print(f"Assalomu alaykum hurmatli Bobojon!\nSiz bu yil nafaqaga chiqdingiz!")
#             else:
#                 print(f"Assalomu alaykum Buvijon!\nSiz {age - 55} yildan beri nafaqa olasiz!")
#         else:
#             print("Siz nafaqa yoshida emassiz!")
#     else:
#         print("Maksimal yosh chegarasi 120 yosh!")
#
# elif jins == "erkak" and yosh.isdigit():
#     age = int(yosh)
#     n_y = age - 60
#     if 0 < age <= 120:
#         if age >= 60:
#             if n_y == 0:
#                 print(f"Assalomu alaykum hurmatli Bobojon!\nSiz bu yil nafaqaga chiqdingiz!")
#             else:
#                 print(f"Assalomu alaykum hurmatli Bobojon!\nSiz {age - 60} yildan beri nafaqa olasiz!")
#         else:
#             print("Siz nafaqa yoshida emassiz!")
#     else:
#         print("Maksimal yosh chegarasi 120 yosh!")
# else:
#     print("Ma'lumot noto'g'ri kiritildi!")


# jins = input("Jinsingizni kiriting (erkak yoki ayol): ").lower()
# yosh = input("Yoshni kiriting: ")
# if yosh.isdigit() and 0 < int(yosh) <= 120:
#     age = int(yosh)
#     limit = 55 if jins == "ayol" else 60 if jins == "erkak" else None
#     if limit:
#         print("Siz nafaqa yoshida emassiz!") if age < limit else print(
#             f"Assalomu alaykum {'Buvijon' if jins=='ayol' else 'Bobojon'}!\n" +
#             (f"Siz bu yil nafaqaga chiqdingiz!" if age == limit else f"Siz {age - limit} yildan beri nafaqa olasiz!")
#         )
#     else:
#         print("Ma'lumot noto'g'ri kiritildi!")
# else:
#     print("Maksimal yosh chegarasi 120 yosh yoki noto‘g‘ri kiritilgan!")



#
# pasword=input("parolni kiriting = ")
#
# if pasword.isdigit():
#     print("parolda faqat raqam bor")
# elif pasword.isalpha():
#     print("parol faqat harflardan iborat raqam ham qoshing ")
# else:
#     print("parol hato")



# yomgir=int(input("yomgir miqdori = "))
# tuproq=input("tuproq sifati(unumdor/ortacha/yomon = ")
# if yomgir > 300 and tuproq == "unumdor":
#     print("yuqori hosil")
# elif yomgir >= 200 and yomgir <=300 and tuproq == "ortacha" :
#     print("ortacha hosil")
# elif yomgir <200 or tuproq == "yomon" :
#     print("past hosil")
# else:
#     print("notogri malumot")

#
# print("DDoS-1../SQLi-2../XSS-3../Zero-Day-4../Brute-Force-5../")
# hujum_turi=int(input("hujum turi = "))






# 160-m
# bal=int(input("0 dan 100 gacha ball kiriting = "))
# if bal<0 or bal > 100 :
#     print("xato ball 0dan 100 gacha bolishi kerak ")
# if bal >0 and bal < 100 :
#     if 90 <= bal <= 100 :
#         print("A")
#     elif 80 <=  bal <= 89 :
#         print("B")
#     elif 70 <= bal <= 79 :
#         print("C")
#     elif 60 <= bal <= 69 :
#         print("D")
#     elif 0 <= bal <= 59 :
#         print("P")
# else:
#     print("xato")

# 2-m
# yosh=int(input("yoshingizni kiritring = "))
# daromad=int(input("daromadni kiritring = "))
# if 0 <= yosh  <= 120 and daromad >= 0 :
#     if yosh < 0 or  yosh >120 or daromad < 0 :
#         print("Xato: Yosh 0-120 oralig‘ida, daromad musbat bo‘lishi kerak.")
#     else:
#         if  yosh < 18 :
#             print("soliq 0%")
#         elif  yosh <= 60 :
#             print("soliq 5% ")
#         elif daromad > 5000 :
#             print(" soliq 20 % ")
#         else:
#             print("soliq 10 % ")
# else:
#     print("soliq 5%")

# 3-m

# kun=int(input("hafta kunini kiriting = "))
# soat=int(input("soatni kieriiting = "))
# if kun < 1 or kun > 7 or soat < 0 or soat > 23 :
#     print("Xato: Kun 1-7, soat 0-23 oralig‘ida bo‘lishi kerak.")
# else:
#     if kun == 6 or kun == 7 :
#         print("dam olish kuni ")
#     else:
#         if 9<= soat <= 17 :
#             print("ish vaqti")
#         else:
#             print("ish vaqtidan tashqari ")

# 4-m
# harorat =int(input("harorat = "))
# yomgir =input("True/False ; ")
# if harorat < -50 or harorat > 60 :
#     print("Xato: Harorat –50°C dan 60°C gacha bo‘lishi kerak.")
# else:
#     if harorat < 0 :
#         print("qor yogishi mumkin")
#     elif yomgir == "True":
#         print("yomgir yogishi mumkin")
#     else:
#         print("sovuq lekin quruq")
#
# 5-m
# masofa =int(input("masofani kiriting = "))
# vaqt=int(input("vaqt kiriting = "))
# if masofa <0 or vaqt < 0 :
#     print("Xato: Masofa va vaqt manfiy bo‘lmasligi kerak.")
# elif masofa <5 :
#     print("piyoda boring ")
# else:
#     if masofa <= 50:
#         if vaqt > 1:
#             print("avtobus")
#         else:
#             print("valosiped")
#     else:
#         print("samalyot")


# yosh=int(input("yoshingizni kiriiting = "))
# daromad=int(input("daromadni kirrtiing = "))
# kredit=float(input("kreditni kiiriting = "))
# if yosh < 18 or yosh > 100 or daromad < 0 or kredit <= 0 :
#     print("Xato: Yosh 18-100 oralig'ida, daromad va kredit summasi musbat bo'lishi kerak.")
# elif yosh < 21 :
#     print(" kredit berilmaydi")
# elif yosh <= 60 :
#     if daromad > kredit * 0.2:
#         print("kredit tasdiqlanadi")
#     else:
#         print("kredit rad etiladi")
# else:
#     print("kredit faqat maxsus shartlarda ")
# 7-m
# ovqat = input("Ovqat turini kiriting (go'sht/baliq/vegetarian): ").lower()
# narx = int(input("Narxni kiriting: "))
#
# if ovqat == "go'sht":
#     if narx > 50:
#         print("Premium go'shtli taom")
#     else:
#         print("Oddiy go'shtli taom")
#
# elif ovqat == "baliq":
#     print("Baliqli taom")
#
# elif ovqat == "vegetarian":
#     if narx > 30:
#         print("Premium vegetarian")
#     else:
#         print("Oddiy vegetarian")
#
# else:
#     print("Noto‘g‘ri ovqat turi kiritildi!")
#8-m
# baxo,daromad=float(input("baxoni kiriting = ")),int(input("daromadni kiriiting = "))
# if baxo < 0 or baxo > 0.5 or daromad < 0 :
#     print("Xato: Baho 0-5.0 oralig'ida, daromad musbat bo'lishi kerak.")
# elif baxo < 0.3 :
#     print("stipendiya yoq")
# elif baxo < 0.4 :
#     if daromad < 1000 :
#         print("oddiy stipendiya ")
#     else:
#         print("stipendiya yoq")
# else:
#     if daromad < 2000 :
#         print("yuqori stipendiya ")
#     else:
#         print("stipendiya yoq")
# #9-m
# daqiqalar=int(input("daqiqalar = "))
# internet=int(input("internet miqdori = "))
# if daqiqalar < 0 or internet< 0 :
#     print("Xato: Daqiqalar va internet manfiy bo'lmasligi kerak.")
# elif daqiqalar < 100 :
#     print("mini tarif ")
# elif daqiqalar <= 500 :
#     if internet > 5 :
#         print("standart tarif")
#     else:
#         print("Ekanom tarif")
# else:
#     print("Premium tarif")
# 10-m
# Harorat=int(input("haroratni kiriting = "))
# shamol=int(input("shamol tezligini kiriting = "))
# if Harorat< -50 or harorat >50 or shamol < 0 :
#     print("Xato: Harorat –50°C dan 50°C gacha, shamol manfiy emas.")
# elif Harorat < 10 and shamol > 10 :
#     print("uyda qoling ")
# elif Harorat <= 25 :
#     if shamol <5 :
#         print("sayir qiling ")
#     else:
#         print("Extiyot boling")
# else:
#     print("suv iching ")
# ishqilib ich qisd
# son=int(input("sonni kiriting = "))
# if son % 3 == 0 and son % 5 == 0:
#     print("fizz buzzz")
# elif son % 3 == 0:
#     print("fizz")
# elif son % 5 == 0:
#     print("buzz")
# else:
#     print(son)
# 11-m
# soat = int(input("Ish soatini kiriting: "))
# tajriba = float(input("Tajribani kiriting (yilda): "))
# if soat < 0 or tajriba < 0:
#     print("Xato: Soat va tajriba manfiy bo'lmasligi kerak.")
# else:
#     if tajriba < 1:
#         ish_haq = soat * 10
#     elif tajriba <= 5:
#         if soat > 40:
#             ish_haq = soat * 15
#         else:
#             ish_haq = soat * 12
#     else:
#         ish_haq = soat * 20
#     print("Umumiy ish haqi: $", ish_haq)
#
# 12-m
# oy=int(input("oy raqamini kiriting = "))
# harorat=int(input("haroratni kriting = "))
# if oy < 1 or oy > 12 or harorat < - 50 or harorat > 50 :
#     print("Xato: Oy 1-12, harorat –50°C dan 50°C gacha bo'lishi kerak.")
# elif oy == 12 or  oy == 1 or oy == 2 :
#     print("Qish")
# elif oy >= 3 and oy <= 5 :
#     if harorat > 15 :
#         print("sovuq baxor ")
# else:
#     if oy >= 6 and oy <= 8 :
#         print("Yoz")
#     else:
#         print("Kuz")
# 13-m
# summa = float(input("Summani kiriting = "))
# mijoz = input("Mijoz (doimiy/yangi) = ").strip().lower()
#
# if summa <= 0:
#     print("Xato: summa musbat bo'lishi kerak.")
# else:
#     if summa < 100:
#         chegirma = 0
#     elif summa <= 500:
#         if mijoz == "doimiy":
#             chegirma = 10
#         else:
#             chegirma = 5
#     else:
#         chegirma = 15
#
#     print(f"Chegirma: {chegirma}%")
# 14-m
# tezlik=int(input("tezlikni kiriting = "))
# hajim= int(input("hajimni kiriting = "))
# if tezlik <= 0 or hajim <= 0 :
#     print("xato tezlik va hajim musbat bolishi kerak")
# elif tezlik <10 :
#     print("yuklash sekin")
# elif tezlik <=50 :
#     if hajim > 100 :
#         print("ortacha yuklash ")
#     else:
#         print("tez yuklash")
# else:
#     print(" juda tez yklash ")
# 15-m
# ball=int(input("ballni kiriting = "))
# jins=input("ayol/erkak : ").lower()
# if ball <0 or ball > 100 :
#     print("Xato: Ball 0 dan 100 gacha bo'lishi kerak.")
# elif jins == "erkak":
#     if ball>80 :
#         print("finalga chiqdi")
#     else:
#         print("saralashdan o'tmadi")
# elif jins == "ayol":
#     if ball > 75 :
#         print("finalga chiqdi")
#     else:
#         print("saralashdan o'tmadi")
# else:
#     print("Xato: Notogri jins kiritildi")
# 16-m
# istemol=int(input("istemolni kiriting = "))
# vaqt=input("vaqt kiriting(kecha/kunduz) = ")
# if istemol < 0 :
#     print("xato istemol manfiy bolmasligi kerak")
# elif vaqt == "kecha" :
#     tolov=istemol*0.05
# elif vaqt == "kunduz" :
#     if istemol > 100 :
#         tolov=istemol*0.1
#     else:
#         tolov=istemol*0.08
# else:
#     print("xato vaqt faqat kecha yoki kunduz bolishi kerak")
# print(f"elektr energiya tolovi : {tolov}")

# 17-m
# fan1=int(input("1-fan ballini kiriting = "))
# fan2=int(input("2-fan ballini kiriting = "))
# if fan1<0 or fan1>100 or fan2 <0 or fan2 > 100 :
#     print("xato ballar 0 dan 100 gacha bolishi kerak")
# elif fan1 > 80 and fan2 > 80 :
#     print("Alo")
# elif fan1>80and fan2>60 or fan2>80and fan1>60 :
#     print("yaxshi")
# else:
#     print("qoniqarli")
# 18-m
# tezlik=int(input("tezlikni kiriting = "))
# guvonoma=input("guvonoma (bor/yoq) = ")
# if tezlik<0 :
#     print("xato tezlik manfiy bolmasligi kerak")
# elif guvonoma=="yoq":
#     print("Jarima:100$")
# else:
#     if tezlik> 60 :
#         print("Jarima:50$")
#     else:
#         print("Jarima:yoq")
#19-m
# summa=int(input("summani kritiing = "))
# mijoz=input("mijoz turi = (doimiy/premium/oddiy) = ")
# if summa<= 0 :
#     print("xato: summa musbat bolishi kerak")
# if mijoz=="oddiy":
#     if summa>200 :
#         print("chegirma =5")
#     else:
#         print("chegirma =0")
# elif mijoz == "premium":
#     if summa >100 :
#         print("chegirma =10")
#     else:
#         print("chegirma =3")
# else:
#     print("xato mijoz turi notogri")
#
# 20-m
# ball=int(input("Ballingizni kirtiing = "))
# yashash=input("Yashash joyingiz ni kirting(shaxar/qishloq) = ")
# if ball <0 or ball > 100:
#     print("Xato ball 0dan 100 gacha bolishi kerak")
# else:
#     if ball >90 :
#         if yashash == "shaxar":
#             print("grant")
#         elif yashash =="qishloq" :
#             print("shartnoma")
#         else:
#             print("xato yashash joyi notogri kiritilgan ")
#     elif ball>= 70 :
#         print("shartnoma")
#     else:
#         print("qabul qilinmadi")
# 21-m
# yosh=int(input("yoshingizni kiriting = "))
# sogliq=input("sogliq holati (yaxshi/yomon) = ")
# oila=int(input("oila azolaringiz nechta = "))
# if yosh <0 or yosh >120 or oila <1 :
#     print("Xato: Yosh 0-120, oila a'zolari 1 dan kam bo'lmasligi kerak.")
# else:
#     if yosh <18 :
#         tolov=0
#     elif yosh <= 60 :
#         if sogliq == "yaxshi" and oila <3 :
#             tolov=100
#         else:
#             tolov=150
#     else:
#         if sogliq == "yomon":
#             tolov=300
#         else:
#             tolov=200
# print(f"Sugurta to'lov : {tolov}")
# 22-m
# avtomabil=input("avtomabil turi(ekonom/premium) = ")
# kunlar=int(input("ijara kunlarini kirtiing = "))
# tajriba=int(input("necha yil mashina haydash tajribangiz bor = "))
# if kunlar <1 or tajriba <0 :
#     print("xato :kunlar 1dan kam emas ,tajriba manfiy emas. ")
# else:
#     if tajriba <2 :
#         print("ijaraga berilmaydi")
#     else:
#         if avtomabil == "ekonom":
#             if kunlar >7 :
#                 tolov = kunlar * 20
#             else:
#                 tolov = kunlar *25
#         elif avtomabil == "premium":
#             if tajriba >5 :
#                 tolov = kunlar*50
#             else:
#                 tolov = kunlar*70
#         else:
#             print("xato : Avtomabil turi notogri ")
# print(f"Ijara tolovi :{tolov}")
# 23-m
# kurs=input("kurs turi (online/offline) = ")
# soat=int(input("kurs davomiyligi necha soat = "))
# holat=input("holat (talaba/ishchi) = ")
# if soat <1 :
#     print("xato : davomiylik 1 soatdan kam bolmasligi kerak. ")
# else:
#     if kurs=="online":
#         if holat=="talaba"and soat>20 :
#             tolov=soat*5
#         else:
#             tolov =soat* 7
#     elif kurs=="offline":
#         if soat >30 :
#             tolov = soat*10
#         else:
#             tolov = soat*12
#     else:
#         print("xato kurs turi notogri")
# print(f"kurs tolovi : {tolov}")
# 24-m
# turi=input("yoqilgi turi = (benzin/dizel/elektr) : ")
# masofa=int(input("yillik masofa = "))
# emissiya=input("emissiya darajasi(past/ortacha/yuqori) = ")
# if masofa <0 :
#     print(" Xato:Masofa manfiy bolmasligi kerak. ")
# else:
#     if turi == "elektr":
#         tolov=0
#     elif turi == "benzin":
#         if emissiya == "yuqori" and masofa > 10000 :
#             masofa*0.05
#         else:
#             tolov = masofa* 0.03
#     elif turi == "dizel":
#         if emissiya == "ortacha" or emissiya == "yuqori":
#             tolov = masofa * 0.07
#         else:
#             tolov = masofa * 0.04
#     else:
#         print("xato: yonilgi turi notogri ")
# print(f"Ekologik tolov : {tolov}")
#
# 25-m
# yosh =int(input("yoshingiz ni kiriting = "))
# mashgulot=input("mashgulot turi (yoga/fitness/boks) = ")
# muddat=int(input(" azolik muddati oy = "))
# if yosh <10 or muddat < 1 :
#     print("Xato : Yosh kamida 10, muddat 1 oydan kam emas")
# else:
#     if yosh < 16 :
#         print("Azolik tasdiqlandi")
#     else:
#         if mashgulot == "yoga" :
#             if muddat > 6 :
#                 tolov= muddat *30
#             else:
#                 tolov = muddat * 40
#         elif mashgulot == "fitness":
#             if yosh > 30 :
#                 tolov = muddat * 50
#             else:
#                 tolov = muddat * 45
#         elif mashgulot == "boks" :
#             tolov=muddat* 60
#         else:
#             print("Xato:  Mashgulot turi notogri")
# print(f"AZOLIK TOLOVI {tolov}")
# 26-m
# summa=int(input("summani kiriting = "))
# mintaqa=input("mintaqa (shaxar/tuman) = ")
# tezkor=input("yetkazib berish (bor/yoq) = ")
# if summa <= 0 :
#     print("summa musbat bolishi garak")
# else:
#     if summa < 50 :
#         tolov=5
#     elif summa <= 200 :
#         if mintaqa == "shaxar" and tezkor == "bor" :
#             tolov =10
#         else:
#             tolov=7
#     else:
#         if mintaqa == "tuman" :
#             tolov = 15
#         else:
#             tolov = 10
# print(f"yetkazib berish tolovi : {tolov}")
# 27-m
# harorat=int(input("tana harorati = "))
# yurak=int(input("yurak urishi bpm = "))
# belgi=input("kasallik belgilari(yoq/yengil/ogir) : ")
# if harorat < 30 or harorat > 42  or yurak < 40 or yurak > 200 :
#     print("Xato : harorat b30-42 C ,yurak urishi 40-200 bpm oraligida bolishi kerak")
# elif harorat < 36 :
#     print("doktor bilan maslahatlashing")
# elif harorat <= 38 :
#     if yurak >100 and belgi == "ogir":
#         print("shoshilinch yordam ")
#     else:
#         print("uyda dam oling")
# else:
#     if belgi == "yengil":
#         print("dori iching")
#     else:
#         print("shifoxonaga boring ")


# 28-m
# kitob=input("kitob turi (ilmiy/roman) = ")
# kun=int(input("ijara muddati kun = "))
# holat=input("holat(True/False) = ")
# if kun<1:
#     print("xato muddat kamida 1 kun bolishi kerak")
# else:
#     if kitob == "ilmiy":
#         if holat == "True" and kun > 10 :
#             tolov=kun *2
#         else:
#             tolov = kun *3
#     elif kitob == "roman":
#         if kun > 15 :
#             tolov = kun *1
#         else:
#             tolov=kun*1.5
#     else:
#         print("Xato: kitob turini notogri kiritdingiz ")
# print(f"Ijara tolovi {tolov}")
# 29-m
# suv = int(input("Suv (m³ da) = "))
# elektr = int(input("Elektr toki (kVt) = "))
# mavsum = input("Mavsum (yoz/qish) = ")
#
# if suv < 0 or elektr < 0:
#     print("Xato: suv va elektr manfiy bo‘lmasligi kerak!")
# elif mavsum == "yoz":
#     if suv > 10 and elektr > 100:
#         tolov = suv * 2 + elektr * 0.1
#     else:
#         tolov = suv * 1.5 + elektr * 0.08
# elif mavsum == "qish":
#     suv_tolov = suv * 1.2
#     if elektr > 150:
#         elektr_tolov = elektr * 0.12
#     else:
#         elektr_tolov = elektr * 0.09
#     tolov = suv_tolov + elektr_tolov
# else:
#     print("Xato: mavsum faqat 'yoz' yoki 'qish' bo‘lishi kerak!")
#     tolov = None
#
# if tolov is not None:
#     print("Umumiy to‘lov =", tolov)
#30-m
# masofa=int(input("masofa = "))
# sayohat=input("sayohat uchun (samalyot/poyezd) = ")
# bagaj=int(input("bagaj ogirligi = "))
# if masofa <= 0 or bagaj <0 :
#     print(" Xato masofa musbat ,bagaj manfiy emas")
# else:
#     if sayohat== "samalyot":
#         if masofa >1000 and bagaj >20 :
#             tolov =masofa*0.5
#         else:
#             tolov=masofa*0.4
#     elif sayohat == "poyezd":
#         if masofa > 500 :
#             tolov = masofa*0.2
#         else:
#             tolov = masofa*0.3
#     else:
#         print("xato :sayoxat turi notogri")
# print(f"Sayohat tolovi : {tolov}")
# 31-m
# summa =int(input("buyurtma summasini kiriting = "))
# xizmat=input("hixzmat tezligi (tezkor/oddiy) = ")
# stol=input("stol turi(oddiy/vip) = ")
# if summa <= 0 :
#     print("XATO: summa musbat bolishi kerak")
# else:
#     if summa <30 :
#         hizmat_haqi = 5
#     elif summa <= 100 :
#         if xizmat == "tezkor" and stol== "vip":
#             xizmat_haqi=10
#         else:
#             xizmat_haqi=7
#     else:
#         if stol == "vip":
#             xizmat_haqi=15
#         else:
#             xizmat_haqi=12
# print(f"xizmat haqi {xizmat_haqi}")
# 32-m
# tajriba=int(input("necha yil tajribaga egasiz = "))
# malaka=input("malaka= (past/ortacha/yuqori)")
# bilish=input("til bilish (True/False) = ")
# if tajriba < 0 :
#     print("Xato : Tajriba manfiy bolmasligi kerak.")
# else:
#     if tajriba <1 :
#         print("Rad etildi")
#     elif tajriba <= 5 :
#         if bilish == "True" and malaka =="yuqori" :
#             print("Qabul qilinadi")
#         else:
#             print("Sinov muddati")
#     else:
#         if malaka =="ortacha" or malaka == "yuqori" :
#             print("Qabul qilindi")
#         else:
#             print("Rad etildi")
# print("Dastur Yakunladni ")
# 33-m
# tur=input("uy turi : (kvartira/villa)")
# soni=int(input("ijarachi sonini kiriting = "))
# joy=input("joylashuv(markaz/chet) = ")
# if soni < 1 :
#     print("Xato :Ijarachi soni kamida 1 bolishi kerak")
# else:
#     if tur == "kvartira" :
#         if joy == "markaz" and soni >2 :
#             tolov = 500
#         else:
#             tolov =400
#     elif tur =="villa":
#         if joy == "chet" :
#             tolov = 800
#         else:
#             tolov = 100
#     else:
#         print("Xato : Uy turi notogri ")
# print(f"Uy ijarasi :{tolov}/oy ")
# 34-m
# kasallik=input("kasallik darajasi = (yengil/ortacha/ogir) = ")
# yosh=int(input("yosh = "))
# shifoxona=input("shifoxona (davlat/xususiy) = ")
# if yosh < 0 or yosh > 120 :
#     print("Xato : yosh 0-120 oraligida bolishi kerak ")
# else:
#     if kasallik == "yengil":
#         if shifoxona == "davlat":
#             tolov = 50
#         else:
#             tolov = 80
#     elif kasallik == "ortacha":
#         if yosh > 50 :
#             if shifoxona == "davlat":
#                 tolov = 100
#             else:
#                 tolov = 150
#         else:
#             if shifoxona == "davlat":
#                 tolov = 80
#             else:
#                 tolov = 120
#     elif kasallik == "ogir" :
#         tolov = 200
#     else:
#         print("xato kasallik darajasi notogri")
# print(f"Tibbiy xizmat tolovi {tolov}")
# 35-m
# ball=int(input("ballni kiriting = "))
# vaqt=int(input("vaqt kiriting = "))
# oyin=input("oyin turini kiriting (tezkor/strategik) = ")
# if ball< 0 or vaqt < 0 :
#     print("Xato ball va vaqt manfiy bolmasligi kerak")
# else:
#     if ball < 100 :
#         print("boshlangich")
#     elif ball <= 500 :
#         if oyin == "tezkor" and vaqt > 10 :
#             print("ortacha daraja")
#         else:
#             print("oddiy daraja ")
#     else:
#         if oyin == "strategik" :
#             print("professional")
#         else:
#             print("Yuqori daraja"
# 36-m
# tamir=input("tamir turi (oddiy / murakkab) = ")
# material=input("material(arzon/sifatli) = ")
# soat=int(input("soat = "))
# if soat < 1 :
#     print("Xato: Ish vaqti kamida 1 soat bo'lishi kerak. " )
# else:
#     if tamir == "oddiy":
#         if material == "arzon" and soat > 5 :
#             tolov = soat * 15
#         else:
#             tolov =soat*20
#     elif tamir == "murakkab":
#         if material == "sifatli" :
#             tolov = soat * 30
#         else:
#             tolov = soat *25
#     else:
#         print("Xato : Tamir turi notogri")
# print(f"tamirlash xarajati : {tolov}")

# 37-m
# konsert=input("konsert turi (pop/rok) : ")
# joy=input("joy turi (oddiy/vip) : ")
# holat=input("holat turi (true/false) : ")
# if konsert != "pop" or konsert != "rok" and joy != "vip" or joy != "oddiy" :
#     print("Xato konsert turi faqat pop yoki rok bolishi kerak va joy vip yoki oddi bolishi kerak")
# else:
#     if konsert == "pop" :
#         if joy == "vip" and royxat == "true" :
#             chipta_narxi = 50
#         elif joy == "oddiy" and holat == "false":
#             chipta_narxi = 70
#     elif konsert == "rok" :
#         if joy == "oddiy" :
#             chipta_narxi = 40
#         elif joy == "vip" :
#             chipta_narxi = 80
# print(f"chipta narxi {chipta_narxi}")
#

# 38-m
# summa=int(input("buyurtma summasini kiriting = "))
# masofa=int(input("masofani kiritng = "))
# vaqt=input("qaysi vaqt= (ish/dam) :")
# if summa < 0 :
#     print("Xato :Buyurtma summasi manfiy bolmasligi kerak")
#     sys.exit()
# if masofa < 0 or masofa > 50 :
#     print("Xato :masoda 0 dan 50 gacha bolishi kerak")
#     sys.exit()
# if vaqt != "ish" or vaqt != "dam" :
#     print("Xato")
# if summa < 20 :
#     yetkaz= 5
# elif summa >= 20 and summa <= 100 :
#     if masofa > 5 and vaqt == "dam" :
#         yetkaz = 8
#     else:
#         yetkaz = 6
# else:
#     if summa > 100 :
#         if masofa > 10 :
#             yetkaz = 10
#         else:
#             yetkaz = 7
# print(f"Yetkazib berish tolov {yetkaz}")
#39-m
# ilova=input("turi (bepul/premium) = ")
# soat=int(input("foydalanish soat = "))
# turi=input("qurilma turi (telefon / planshet)=  ")
# if ilova == "bepul" and ilova == "premium":
#     print("Xato : Ilova turi bepul yoki premium bolishi kerak ")
#     sys.exit()
# if soat < 0 or soat > 24 :
#     print("Xato ")
#     sys.exit()
# if turi != "telefon" or turi != "planshet":
#     print("Xato qurilma turi faqat telefon yoki planshet bolishi kerak")
#     sys.exit()
# if turi == "bepul":
#     if soat > 10 :
#         print("premiumga oting ")
#     else:
#         print("davom eting ")
# elif turi == "premium":
#     if turi  == "telefon":
#         if soat > 5 :
#             obuna_tolov = 10
#         else:
#             obuna_tolov = 8
#     else:
#         obuna_tolov = 8
# elif turi == "planshet":
#     obuna_tolov = 12
# prinr(f"obuna tolovi {obuna_tolov}")
# 40-m
# turi=input("osimlik  turi = (gul/meva/sabzavot) : ")
# miqdor=int(input("suv miqdori = "))
# tuproq=input("tuproq turi (qumli/loyli) = ")
# if turi not in ["gul","meva","sabzavot"]:
#     print("Xato osimlik turi faqqat gul , meva , sabzavot bolishi keak ")
#     exit()
# if miqdor < 0 or miqdor > 50 :
#     print("Xato ")
#     exit()
# if tuproq not in ["qumli","loyli"]:
#     print("Xato ")
#     exit()
# if turi == "gul" :
#     if tuproq not in ["qumli","loyli"]:
#         print("Xato ")
#         exit()
# if turi == "gul" :
#     if tuproq == "qumli" and miqdor > 5 :
#         print("Yaxshi o'sadi")
#     else:
#         print("suvni kopaytiring")
# elif turi == "meva":
#     if tuproq == "loyli":
#         print("Ideal sharoit")
#     else:
#         print("Tuproqni o'zgartiring ")
# elif turi == "sabzovot" :
#         if miqdor > 10 :
#             print("Yaxshi hosil")
# else:
#     print("suv yetarli emas")
# 41-m
# lavozim=input("lavozim = (manager/odatiy ) : ")
# tajriba=int(input("necha yil tajribangiz bor = "))
# ish=int(input("ish soati = "))
# loyiha=int(input("loyiha soni= "))
# daromad=int(input("daromadni kiriting = "))
# if lavozim not in ["manager","odatiy ","lavozim"]:
#     print("Xato :Lavozim faqat aytilganidek bolishi kerak")
#     exit()
# if tajriba <0 or tajriba > 40 :
#     print("Xato ")
#     exit()
# if ish < 0 or ish > 300 :
#     print("Xato ")
#     exit()
# if loyiha < 0 or loyiha > 20 :
#     print("Xato ")
#     exit()
# if daromad < 0  or daromad > 100 :
#     print("Xato ")
#     exit()
# if tajriba < 3 :
#     if ish < 100 :
#         bonus = 0
#     else:
#         if loyiha > 5 :
#             bonus = 500
#         else:
#             bonus = 300
# elif tajriba >= 3 and tajriba <= 7 :
#     if lavozim == "manager" :
#         if daromad > 10 and loyiha > 3 :
#             bonus = 2000
#         else:
#             bonus = 1000
#     else:
#         if lavozim == "odatiy":
#             if ish > 200 :
#                 bonus = 800
#             else:
#                 bonus = 600
# else:
#     if lavozim == "manager":
#         if daromad > 15 and loyiha > 10 :
#             bonus = 5000
#         else:
#             bonus = 3000
#     else:
#         if lavozim == "odatiy":
#             bonus = 1500
# print(f"Bonus :{bonus}")
# yuk=input("yuk turi (oddiy/ogir) = ")
# masofa=int(input("masofa = "))
# transport=input("transport turi (yuk/temiryol) = ")
# yetkazish=input("yetkazib berish (tezkor/oddiy) =  ")
# havo=input("havo (yaxshi/yomon) = ")
#
# sayohat=input("sayohat turi (tabiat/tarixiy) = ")
# masofa = int(input(" masofani kiriting = "))
# guruh=int(input("gurux hajmi = "))
# tur=input("transport turini kriting (avtobus/taksi)= ")
# havo=input("havo kriting(yaxshi/yomon)  = ")
# if sayohat not in ["tabiat", "tarixiy"]:
#     print("Xato")
#     exit()
# if masofa <0 or masofa > 1000 :
#     print("Xato")
#     exit()
# if guruh < 1 or guruh > 50 :
#     print("Xato")
#     exit()
# if tur == "tabiat" :
#     if masofa < 100 and guruh > 10 :
#         narx= 0.2
#     else:
#         if tur == "avtobus" and havo == "yaxshi" :
#             narx = 0.15
#         else:
#             narx = 0.25
# else:
#     if tur == "tarixiy" :
#         if masofa > 200 and havo == "yomon":
#             narx = 0.6
#         else:
#             narx= 0.4
# print(f"sayoxat narxi {narx}")

# list=["luiza","nurxan","durdona","aziza","mohigul","abdulaziz","charosbonu","zuhrajon","jayrona","noila","akmurod","sherzod","muxammadjon","dilnura","amina","zebuzar"]
# print(len(list))
# print(list[0])




# nums = [2,5,1,8]
# print(nums[0])
# print(nums[1])
# print(nums[2])
# print(nums[3])
# print(nums[-1])
# nums[1:3]5,1
# nums[:3]2,5,1
# nums[1:]5,1,8
# nums[::2] 2,1



# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# print(matrix[0])
# print(matrix[1])
# print(matrix[2])
# print(matrix[2][0])

# count - tuple da biror element nnecha marta   qatnashganini sanaydi
# index - element tuple dagi ornini qaytaradi  yoki element dagi indexni chiqaradi
#
# # list metodlari
# nums = [2,5,1,8]
# nums.remove(1)
# print(nums) remove- ncha elementni delet qilish
# nums = [10,3,5,6,7]
# nums.sort()
# print(nums) sort - kichikdan katta ga
# reverse - teskari qilish





# pc=input("root&&kali# ")
# if pc == "ls" :
#     print("Doccments , hack , insta.py , camphish, images")
# pc=input("root&&kali# ")
# if pc == "cd hack":
#     print("root&&kali/hack")
# pc=input("root&&kali#/hack ")
# if pc == "ls":
#     print("Doccments , hack.py , insta.py , camphish, images")
# pc=input("root&&kali#/hack ")
# if pc == "cd hack.py":
#     print(""
#           "[1] instagram hack"
#           "[2] brute force"
#           "[3]web attack"
#           "[4]wifi pasword")
# pc=input("[1] instagram hack"
#           "[2] brute force"
#           "[3]web attack"
#           "[4]wifi pasword ")
# if pc == 1 :
#     print("instagram user: ")

# list bn tuple 20 -masala
#
# meva=['olma','banan','uzum']
# z=meva.append('nok')
# print(meva)
# print(len(meva))
# if 'olma' in meva:
#     print('True')
# else:
#     print('False')
# print(meva.index('banan'))
# print(meva)


# 2
# colors = ['qizil','yashil','kok']
# s= colors.append('sariq')
# print(colors)
# colors.sort()
# print(colors)
# print(len(colors))
# if 'yashil' in colors:
#     print("True")
# else:
#     print("False")
# print(colors)


# 3
# cites=['toshkent','samarqand','buxoro']
# cites.append('xiva')
#
# print(cites)
# x= cites.index('samarqand')
# print(x)
# print(len(cites))
# print(cites.sort())
# print(cites)
# 4

# numbers=[3,2,1,4,5,8,7,6,9]
# numbers.append(10)
# print(numbers)
# numbers.sort()
# print(numbers)
# x=len(numbers)
# print(f"royxat uzunligi :{x}")
# if 8 in numbers:
#     print("yes")
# else:
#     print("no")
# print(numbers)

# 5
# animals=['cat','dog','rabbit']
# animals.append('boliq')
# print(animals)
# animals.sort()
# print(animals)
# print(animals.index('dog'))
# x= len(animals)
# print(f"royxat uzunligi : {x}")
# 6
# fruits = ['olma', 'banan', 'uzum', 'nok']
# fruits.append('kivi')
# print(fruits)
# fruits.remove('banan')
# print(fruits)
# fruits.insert(2, 'shaftoli')
# print(fruits)
# fruits.sort()
# print(f"tartiblangan royxat : {fruits}")
# x=len(fruits)
# print(f'royxat uzunligi :{x}')
# if 'kivi' in fruits:
#     print("yes")
# else:
#     print("no")
# print(fruits)
# fruits.sort(reverse=True)
# print(f"teskari tartib : {fruits}")
# df=fruits.copy()
# df.append("ananasss")
# print(f"orginal :{fruits} va nusxa : {df}")
#
# 7
# menu = ['osh', "lag'mon", 'shashlik', 'somsa']
# menu.append('manti')
# menu.append('norin')
# print(menu)
# menu.sort()
# print(f"alifbo tartibidagi :{menu}")
# 3-m
# my_dict = {"ism": "Olim", "yosh": 28, "shahar": "Samarqand"}
# print(my_dict)
#
# lugat = {"ism": "Nargiza", "yosh": 22}
# print(lugat)  # {'ism': 'Nargiza', 'yosh': 22}
#
# lug=dict(helo="salom", bir=4)
# print

# # Boshlang'ich dictionary
# shaharlar = {
#     "Toshkent": 2500000,
#     "Samarqand": 1100000,
#     "Buxoro": 500000,
#     "Namangan": 900000
# }
#
# # 1. "Andijon" ni 600000 aholisi bilan qo‘shish
# shaharlar["Andijon"] = 600000
#
# # 2. "Toshkent" aholisini 2600000 ga o‘zgartirish
# shaharlar["Toshkent"] = 2600000
#
# # 3. "Buxoro" ni o‘chirish
# del shaharlar["Buxoro"]
#
# # 4. Umumiy aholining yig‘indisi
# umumiy = sum(shaharlar.values())
# print("Umumiy aholi:", umumiy)
#
# # 5. O‘rtacha aholi
# ortalama = umumiy / len(shaharlar)
# print("O‘rtacha aholi:", int(ortalama))
#
# # 6. Eng ko‘p aholiga ega shahar
# eng_kop = max(shaharlar, key=shaharlar.get)
# print("Eng ko‘p:", eng_kop)
#
# # 7. Eng kam aholiga ega shahar
# eng_kam = min(shaharlar, key=shaharlar.get)
# print("Eng kam:", eng_kam)
#
# # 8. Shaharlar ro‘yxati
# print("Shaharlar:", list(shaharlar.keys()))
#
# # 9. Aholilar sonini tartiblash (kichikdan kattaga)
# print("Tartiblangan aholi:", sorted(shaharlar.values()))
#
# # 10. Dictionary bo‘sh yoki yo‘qligini tekshirish
# if len(shaharlar) == 0:
#     print("Bo'sh")
# else:
#     print("Bo'sh emas")
# 4-m
# books = {"Alximik": "Paulo Koelyo", "Shaytanat": "Tohir Malik", "1984": "George Orwell"}
# books.update({"O‘tkan kunlar": "Abdulla Qodiriy"})
# print(books)
# books.update({"Alximik":"Paulo Coelho"})
# print(books)
# del books["1984"]
# print(books)
# print(len(books))
# print(books.values())
# print(sorted(books.keys()))
# print(books.get("Shaytanat"))
# print(len(books))
# if  "O'tkan kunlar" in books:
#     print("yes")
# else:
#     print("no")
# print(books.clear())



# 5-m
# currencies = {"USD": 12600, "EUR": 13500, "RUB": 140}
# currencies.update({"GBP":16000 })
# print(currencies)
# currencies.update({"USD":12700})
# print(currencies)
# del currencies["RUB"]
# print(currencies)
# print(sum(currencies.values()))
# print(max(currencies.values()))
#
#
#
# print(min(currencies.values()))
# print(currencies.keys())
# print(sorted(currencies.keys()))
# print(currencies.get("EUR"))
# if len(currencies) == 0 :
#     print( "bosh ")
# else:
#     print( "bosh emas")

# 6-m
# inventory = {"suv": 50, "non": 100, "shokolad": 20}
# inventory.update({"cola":30})
# print(inventory)
# inventory.update({"non":80})
# print(inventory)
# del inventory["shokolad"]
# print(inventory)
# print(sum(inventory.values()))
# print(min(inventory.keys()))
# print(max(inventory.keys()))
# print(inventory.keys())
# print(sorted(inventory.keys()))
# print(sorted(inventory.values()))
# print(inventory.get("suv"))
# if len(inventory) == 0 :
#     print("bosh")
# else:
#     print(f"bosh amasqu : {inventory}")

# 7-m
# athletes = {"Ali": 150, "Vali": 120, "Sardor": 180}
# athletes.update({"Nodir":130})
# print(athletes)
#
# athletes.update({"Vali":140})
# print(athletes)
# del athletes["Sardor"]
# print(athletes)
#
# print(sum(athletes.values()))
#
# print(sum(athletes.values())/len(athletes.values()))
#
# print(max(athletes, key=athletes.get))   # Eng ko‘p ochko olgan
# print(min(athletes, key=athletes.get))   # Eng kam ochko olgan
#
# print(athletes.keys())
# print(sorted(athletes.values()))
# if len(athletes) == 0 :
#     print("bosh")
# else:
#     print(f"bosh amas qara : {athletes}")
# 8-m
# menu = {"osh": 25000, "shashlik": 30000, "somsa": 5000}
# menu.update({"lag'mon":20000})
# print(menu)
# menu.update({"somsa":6000})
# print(menu)
# del menu["shashlik"]
# print(menu)
# print(sum(menu.values()))
# print(max(menu, key=menu.get))
# print(min(menu, key=menu.get))
# print(menu.keys())
# print(sorted(menu.values()))
# print(menu.get("osh"))
# if len(menu) == 0 :
#     print("bosh")
# else:
#     print(f"bosh emas : {menu}")
# 9-m
# faculties = {"IT": 120, "Matematika": 80, "Filologiya": 60}
# faculties.update({"Fizika":90})
# print(faculties)
# faculties.update({"IT":130})
# print(faculties)
# del faculties ["Filologiya"]
# print(faculties)
# print(max(faculties, key=faculties.get))
# print(min(faculties, key=faculties.get))
# print(faculties.keys())
# print(sorted(faculties.values()))
# if len(faculties) == 0:
#     print("yoq hech narsa bosh ber")
# else:
#     print(f"bosh amas : {faculties}")
# 10-m
# joy = {"Parij": 500, "Dubay": 300, "Istanbul": 200}
# joy.update({"London":450})
# print(joy)
# joy.update({"Istanbul": 250})
# print(joy)
# del joy["Dubay"]
# print(joy)
# print(sum(joy.values()))
# print(max(joy, key=joy.get))
# print(min(joy, key=joy.get))
# print(joy.keys())
# print(sorted(joy.values()))
# print(joy.get("Parij"))
# if len(joy) == 0 :
#     print("boshliq")
# else:
#     print(f"bosh emas /: {joy}")

# setlar mavzusi to'plam

# git clone https://github.com/TheSploit/Hack-Cam_Phone
# git clone https://github.com/TheSploit/Hack-Cam_Phone



# students = {'Ali', 'Vali', 'Sami'}
# students.add("Aziz")
# print(students)
# students.remove("Sami")
# print(students)
# if "Jamshid" in students:
#     print("Jamshid bor")
# else:
#     print("Jamshid yoq")
# students.add("Jamshid")
# print(students)
# more_nums={3,6,7}
# print(more_nums)
# print(students.intersection())
# students.union(more_nums)
# print(students)
# print(max(students, key=len))
# print(min(students, key=len))


# cities = {"Toshkent": 2500000, "Samarqand": 550000, "Buxoro": 280000}
# cities.update({"Andijon":600000})
# print(cities)
# cities.update({"Toshkent":2600000})
# print(cities)
# del cities["Buxoro"]
# print(sum(cities.values()))
# print(sum(cities.values())/len(cities.values()))
# print(max(cities, key=cities.get))
# print(min(cities, key=cities.get))
# print(cities.keys())
# print(sorted(cities.values()))
# if len (cities) == 0 :
#     print(" bosh")
# else:
#     print("bosh emas")

# phones = {"iPhone 15": 12000000, "Samsung S24": 9000000, "Xiaomi 14": 6000000}
# phones.update({"Redmi Note 13":4500000})
# print(phones)
# phones.update({"Samsung S24":8500000})
# print(phones)
# del phones["Xiaomi 14"]
# print(phones)
# print(sum(phones.values()))
# print(sum(phones.values())/ len(phones.values()))
# print(max(phones, key=phones.get))
# print(min(phones, key=phones.get))
# print(phones.sort(key=phones.get, reverse=True))
# print(phones.keys())
# print(phones.values())
# phones.get("iPhone 15")
# print(phones)

# employees = {"Anvar": 8000000, "Malika": 12000000, "Javohir": 10000000}
#
# employees.update({"Dilnoza":9000000 })
# print(employees)
# employees.update({"Anvar":8500000  })
# print(employees)
# del employees["Javohir"]
# print(employees)
# print(sum(employees.values()))
# print(sum(employees.values())/len(employees.values()))
# print(max(employees , key=employees.get))
# print(min(employees , key=employees.get))
# print(sorted(employees.keys()))
# yuqori_maoshli = sum(1 for v in employees.values() if v > 10000000)
# print("10 000 000 dan yuqori maosh oladiganlar soni:", yuqori_maoshli)
# nusxa_list = employees.copy()
# print(nusxa_list)

#
# schedule = {"Matematika": 5, "Ona tili": 4, "Tarix": 3, "Fizika": 4}
# schedule.update({"Ingliz":3})
# print(schedule)
# del schedule["Tarix"]
# print(schedule)
# print(sum(schedule.values()))
# print(sum(schedule.values())/len(schedule.values()))
# print(max(schedule, key=schedule.get))
# print(min(schedule, key=schedule.get))
# print(list(schedule.keys()))
# print(len(schedule))
# print(sorted(schedule.values()))

# car_sales = {"Toyota": 150000, "Chevrolet": 80000, "BMW": 45000, "Mercedes": 50000}
# car_sales.update({"Tesla": 60000})
# print(car_sales)
# car_sales.update({"Chevrolet":90000})
# print(car_sales)
# del car_sales["BMW"]
# print(car_sales)
# print(sum(car_sales.values()))
# print(max(car_sales, key=car_sales.get))
# print(min(car_sales, key=car_sales.get))
# print(list(car_sales.values()))
# print(sorted(car_sales.items()))
# car_sales.get("Toyota")


# Model (M)     -> Ma'lumotlar bazasi strukturasi
# Template (T)  -> Foydalanuvchi interfeysi (HTML)
# View (V)      -> Biznes logika va controller










#
# 3-m
# students = {'Ali', 'Vali', 'Sami'}
# students.add('Aziz')
# print(students)
# students.remove('Sami')
# print(students)
# print('Jamshid' in students)
# students.add('Jamshid')
# print(students)
# new_students = {'Vali', 'Diyor'}
# students.update(new_students)
# print(students)
# print(students.intersection(new_students))
# print(students.difference(new_students))
# graduates = {'Ali', 'Jamshid'}
# print(graduates)
# print(students.symmetric_difference(graduates))
# print("students:", students)
# print("new_students:", new_students)
# print("graduates:", graduates)
# 4-m
# numbers = {1, 2, 3, 4}
# numbers.add(5)
# print(numbers)
# numbers.discard(2)
# print(numbers)
# print(10 in numbers)
# more_nums = {3, 6, 7}
# print(more_nums)
# numbers.update(more_nums)
# print(numbers)
# print(numbers.intersection(more_nums))
# print(numbers.difference(more_nums))
# print(numbers.union(more_nums))
# print(max(numbers))
# print(min(numbers))
# 5-m
# animals = {'cat', 'dog', 'fish'}
#
# animals.add('rabbit')
# print(animals)
#
# animals.remove('dog')
# print(animals)
#
# print('parrot' in animals)
# animals.add('parrot')
# print(animals)
# more_animals = {'lion', 'cat'}
# print(more_animals)
# animals.update(more_animals)
# print(animals)
# print(animals.difference(more_animals))
# print(sorted(animals))
# print(len(animals))
# print(animals)
# 6-Masala
# cart = {'milk', 'bread', 'cheese'}
# cart.add('butter')
# print(cart)
# cart.remove('milk')
# print(cart)
# print('jam' in cart)
# cart.add('jam')
# print(cart)
# new_items = {'bread', 'yogurt'}
# print(new_items)
# cart.update(new_items)
# print(cart)
# print(cart.difference(new_items))
# print(cart.intersection(new_items))
# print(bool(cart))
# print(cart)
#
# # 7-Masala
# subjects = {'Math', 'Physics'}
# subjects.add('Biology')
# print(subjects)
# subjects.discard('Math')
# print(subjects)
# print('Chemistry' in subjects)
# subjects.add('Chemistry')
# print(subjects)
# extra = {'History', 'Physics'}
# print(extra)
# all_subjects = subjects.union(extra)
# print(all_subjects)
# subjects_copy = subjects.copy()
# print(subjects_copy)
# subjects_copy.add('Geography')
# print(subjects_copy)
# print(subjects.symmetric_difference(extra))
# print(subjects, extra, all_subjects)
#
# # 8-Masala
# cities = {'Tashkent', 'Samarkand'}
# cities.add('Bukhara')
# print(cities)
# cities.remove('Samarkand')
# print(cities)
# print('Khiva' in cities)
# cities.add('Khiva')
# print(cities)
# uzbek_cities = {'Andijan', 'Namangan', 'Tashkent'}
# cities.update(uzbek_cities)
# print(cities)
# print(cities.difference(uzbek_cities))
# print(cities.intersection(uzbek_cities))
# print(sorted(cities))
# print(len(cities))
# print(cities)
#
# # 9-Masala
# brands = {'Nike', 'Adidas'}
# brands.add('Puma')
# print(brands)
# brands.discard('Adidas')
# print(brands)
# print('Reebok' in brands)
# brands.add('Reebok')
# print(brands)
# local_brands = {'Sabr', 'Nike'}
# all_brands = brands.union(local_brands)
# print(all_brands)
# print(brands.difference(local_brands))
# brands_copy = brands.copy()
# print(brands_copy)
# brands_copy.clear()
# print(brands_copy)
# print(brands, local_brands)
#
# # 10-Masala
# books = {'1984', 'Hamlet', 'Inferno'}
# books.add('Animal Farm')
# print(books)
# books.remove('Inferno')
# print(books)
# print('Hamlet' in books)
# books.add('Fahrenheit 451')
# print(books)
# new_books = {'1984', 'Dune'}
# books.update(new_books)
# print(books)
# print(books.difference(new_books))
# print(books.intersection(new_books))
# print(sorted(books))
# print(books)
#
# # 11-Masala
# invited = {'Ali', 'Vali', 'Salim'}
# arrived = {'Vali', 'Sami'}
# invited.add('Aziza')
# print(invited)
# common = invited.intersection(arrived)
# print(common)
# not_arrived = invited.difference(arrived)
# print(not_arrived)
# all_guests = invited.union(arrived)
# print(all_guests)
# invited.clear()
# print(invited)
# arrived.discard('Sami')
# print(arrived)
# arrived.add('Sardor')
# print(arrived)
# unexpected = arrived.difference({'Vali', 'Sami'})
# print(unexpected)
# print(len(arrived))
# print(invited, arrived)
#
# # 12-Masala
# udemy = {'Alisher', 'Dilshod', 'Malika'}
# coursera = {'Malika', 'Zafar'}
# udemy.add('Shahnoza')
# print(udemy)
# both = udemy.intersection(coursera)
# print(both)
# only_coursera = coursera.difference(udemy)
# print(only_coursera)
# all_students = udemy.union(coursera)
# print(all_students)
# udemy_copy = udemy.copy()
# print(udemy_copy)
# udemy_copy.discard('Dilshod')
# print(udemy_copy)
# one_course = udemy.symmetric_difference(coursera)
# print(one_course)
# print(sorted(all_students))
# print(len(udemy), len(coursera))
# print(udemy, coursera)
#
# # 13-Masala
# it_vacancy = {'Azamat', 'Javlon', 'Sarvar'}
# design_vacancy = {'Javlon', 'Sabrina'}
# it_vacancy.add('Kamila')
# print(it_vacancy)
# only_it = it_vacancy.difference(design_vacancy)
# print(only_it)
# both_jobs = it_vacancy.intersection(design_vacancy)
# print(both_jobs)
# only_design = design_vacancy.difference(it_vacancy)
# print(only_design)
# all_applicants = it_vacancy.union(design_vacancy)
# print(all_applicants)
# combined_copy = all_applicants.copy()
# print(combined_copy)
# combined_copy.discard('Sarvar')
# print(combined_copy)
# different = it_vacancy.symmetric_difference(design_vacancy)
# print(different)
# print(len(it_vacancy), len(design_vacancy))
# print(sorted(all_applicants))
#
# # 14-Masala
# students = {'Ali', 'Soliha', 'Bobur'}
# checked = {'Bobur', 'Ali'}
# checked.add('Gulbahor')
# print(checked)
# not_checked = students.difference(checked)
# print(not_checked)
# sorted_checked = sorted(checked)
# print(sorted_checked)
# all_students = students.union(checked)
# print(all_students)
# print(len(checked))
# checked_copy = checked.copy()
# checked_copy.discard('Ali')
# print(checked_copy)
# sym_diff = students.symmetric_difference(checked)
# print(sym_diff)
# print(bool(students), bool(checked))
# common = students.intersection(checked)
# print(common)
# print(students, checked)
#
# # 15-Masala
# toshkent_trip = {'Olim', 'Rustam', 'Ziyoda'}
# samarkand_trip = {'Ziyoda', 'Kamola'}
# toshkent_trip.add('Nodira')
# print(toshkent_trip)
# both_trips = toshkent_trip.intersection(samarkand_trip)
# print(both_trips)
# only_toshkent = toshkent_trip.difference(samarkand_trip)
# print(only_toshkent)
# all_travelers = toshkent_trip.union(samarkand_trip)
# print(all_travelers)
# sym_diff = toshkent_trip.symmetric_difference(samarkand_trip)
# print(sym_diff)
# toshkent_trip.discard('Ziyoda')
# print(toshkent_trip)
# trip_copy = toshkent_trip.copy()
# trip_copy.clear()
# print(trip_copy)
# print(len(toshkent_trip), len(samarkand_trip))
# print(sorted(toshkent_trip))
# print(toshkent_trip, samarkand_trip)
#
# # 16-Masala
# online_orders = {'Ulugbek', 'Shoira', 'Ibrohim'}
# cash_orders = {'Ibrohim', 'Dilshod'}
# online_orders.add('Muzaffar')
# print(online_orders)
# only_cash = cash_orders.difference(online_orders)
# print(only_cash)
# both_methods = online_orders.intersection(cash_orders)
# print(both_methods)
# sym_diff = online_orders.symmetric_difference(cash_orders)
# print(sym_diff)
# all_customers = sorted(online_orders.union(cash_orders))
# print(all_customers)
# orders_copy = online_orders.copy()
# print(orders_copy)
# orders_copy.clear()
# print(orders_copy)
# print(len(online_orders), len(cash_orders))
# cash_orders.discard('Dilshod')
# print(cash_orders)
# print(online_orders, cash_orders)
#
# # 17-Masala
# football = {'Otabek', 'Ali'}
# basketball = {'Ali', 'Javohir'}
# football.add('Farrux')
# print(football)
# both_sports = football.intersection(basketball)
# print(both_sports)
# only_football = football.difference(basketball)
# print(only_football)
# only_basketball = basketball.difference(football)
# print(only_basketball)
# all_players = football.union(basketball)
# print(all_players)
# sym_diff = football.symmetric_difference(basketball)
# print(sym_diff)
# football.discard('Ali')
# print(football)
# basket_copy = basketball.copy()
# print(basket_copy)
# basket_copy.clear()
# print(basket_copy)
# print(football, basketball)
#
# # 18-Masala
# registered = {'a@gmail.com', 'b@gmail.com', 'c@gmail.com'}
# verified = {'b@gmail.com', 'c@gmail.com', 'd@gmail.com'}
# registered.add('e@gmail.com')
# print(registered)
# not_verified = registered.difference(verified)
# print(not_verified)
# both = registered.intersection(verified)
# print(both)
# all_emails = registered.union(verified)
# print(all_emails)
# diff = registered.difference(verified)
# print(diff)
# sym_diff = registered.symmetric_difference(verified)
# print(sym_diff)
# print(sorted(registered))
# print(len(registered), len(verified))
# registered.discard('c@gmail.com')
# print(registered)
# print(registered, verified)
#
# # 19-Masala
# present = {'Asilbek', 'Nodir', 'Gulnoza'}
# late = {'Gulnoza', 'Madina'}
# present.add('Madina')
# print(present)
# only_late = late.difference(present)
# print(only_late)
# on_time = present.difference(late)
# print(on_time)
# all_students = present.union(late)
# print(all_students)
# sym_diff = present.symmetric_difference(late)
# print(sym_diff)
# present.discard('Asilbek')
# print(present)
# present_copy = present.copy()
# print(present_copy)
# present_copy.clear()
# print(present_copy)
# print(sorted(present))
# print(present, late)
#
# # 20-Masala
# taken = {'Lola', 'Shoxrux', 'Muhammad'}
# returned = {'Muhammad', 'Lola'}
# taken.add('Suhrob')
# print(taken)
# not_returned = taken.difference(returned)
# print(not_returned)
# print(len(returned))
# all_books = taken.union(returned)
# print(all_books)
# only_taken = taken.difference(returned)
# print(only_taken)
# sym_diff = taken.symmetric_difference(returned)
# print(sym_diff)
# taken.discard('Shoxrux')
# print(taken)
# taken_copy = taken.copy()
# print(taken_copy)
# sorted_taken = sorted(taken)
# print(sorted_taken)
# print(taken, returned)

#
# For tsiklisiz (juda noqulay!)
# print(1)
# print(2)
# print(3)
# print(4)
# print(5)
# ... 100 gacha davom etadi!
# For tsikli bilan (qulay!)
# for i in range(1, 101):
#     print(i)

# for son in range(3):
#     print(son)  # 0, 1, 2
#
# for harf in "salom":
#     print(harf)  # s, a, l, o, m


# Loop -> Цикл -> Tsikl

# 1. For - Uchun
# 2. While - Toki

# elementlar = 'ABCDE'

# for element in elementlar:
#     print(element)
#
# talabalar = ['Zuhrajon', 'Durdona', 'Luiza', 'Muhammadjon', 'Abdulaziz', 'Sherzodbek', 'Akmurod']
#
# for indeks in range(len(talabalar)):
#     print(f"{indeks}: {talabalar[indeks]}")
#
# # range (oraliq) - bu maxsus funksiya bo'lib, u berilgan diapazondagi sonlar ketma-ketligini hosil qiladi.
#
# print(range(9)) # 0, 1, 2, 3, 4, 5, 6, 7, 8
# print(range(9999, 100000000000000))
# for i in range (3):
#     print("1-sikl")
#     print("2-sikl")
#     print("3-sikl")
# else:
#     print("sikl tugadi")
# color = ["olma","arik","shaptoli","bexi"]
# photo = ["mega","pixel","status"]
# for i in color:
#     for j in photo:
#         print(i,j)
#
# for i in range (11):
#     print(f"1 dan 10gacha sonlar :{i}")
# ismlar=["Ali", "Vali", "Hasan", "Malika", "Zuhra"]
# for i in ismlar :
#     print(i)

# students = ['aziza','dilnoza','farrux','sarvar']
# for student in students:

# ismlar = ["Ali", "Vali", "Hasan", "Malika", "Zuhra"]

# ----------------------------------------------------
# print("1 dan 10 gacha sonlar : ")
# for i in range (11):
#     print(i)
# ------------------
# ismlar = ["Ali", "Vali", "Hasan", "Malika", "Zuhra"]
# print("Dostlarim : ")
# for i in ismlar:
#     print(f"Salom : {i}")
# -----------------------------
# print("1dan 100 gacha juft sonlar : ")
# for i in range (1,101):
#     if i % 2 == 0:
#         print(i ,  end=", ")
# ---------------------------------------
# son = 0
# print("1 dan 50 gacha sonlar yigindisi : ")
# for i in range(1,51):
#     son = son + i
#     print(son)
# -------------------------------------------------
# matn = input("Matn kiriting: ")
# schotchik = 0
# for belgi in matn:
#     schotchik += 1
# print(f"Matn uzunligi: {schotchik} belgi")
# ======================================================
# matn = input("Matn kiriting: ")
# uzunlik = 0
# for belgi in matn:
#     uzunlik += 1
# print("Matn uzunligi:", uzunlik, "belgi")
# ------------------------------
# count = 0
# print("1 dan 50 gacha 3 ga bo'linadigan sonlar:")
# for i in range(1, 51):
#     if i % 3 == 0:
#         print(i, end=" ")
#         count += 1
# print("jami:", count, "ta son")
# -------------------
# matn = input("Matn kiriting: ").lower()
# unlilar = "aeiouаеёиоуыэюя"
# count = 0
# for belgi in matn:
#     if belgi in unlilar:
#         count += 1
# print("Jami unli harflar:", count, "ta")
# ----=-------------=----------------=--------------=-
# sonlar = [23, 67, 12, 89, 45, 34, 91, 56, 78]
# eng_katta = sonlar[0]
# for son in sonlar:
#     if son > eng_katta:
#         eng_katta = son
# print("Listdagi eng katta son:", eng_katta)
# ---------------------------------
# son = input("Son kiriting: ")
# yigindi = 0
# for raqam in son:
#     if raqam.isdigit():
#         yigindi += int(raqam)
# print("Raqamlar yig'indisi:", yigindi)
# -----------------------------------------------=
# n = int(input("Son kiriting: "))
# if n < 0:
#     print("Manfiy sonlarning faktoriali aniqlanmagan!")
# else:
#     fakt = 1
#     for i in range(1, n + 1):
#         fakt *= i
#     print(f"{n}! =", fakt)
# ------------------------------------------------------------=
# print(" JADVAL ")
# print("============================================================")
# print("    |", end="")
# for i in range(1, 10 + 1):
#     print(f"{i:5}", end="")
# print()
# print("-" * 60)
# for i in range(1, 11):
#     print(f"{i:3} |", end="")
#     for j in range(1, 11):
#         print(f"{i*j:5}", end="")
#     print()
# ========================================================-
# n = int(input("Piramida balandligi: "))
#
# print("piramidaa")
#
# for qator in range(1, n + 1):
#     bosh_joy = n - qator
#     yulduz = 2*qator - 1
#     print(" " * bosh_joy + "*" * yulduz)
# --------------------------------------------------------------------
# a, b = 0, 1
# print("Fibonachchining birinchi 10 ta soni:")
# for i in range(10):
#     print(a, end=" ")
#     a, b = b, a + b
#------------------------------------------------------
# print("1 dan 100 gacha tub sonlar:")
# for son in range(2, 101):
#     tub = True
#     for i in range(2, son):
#         if son % i == 0:
#             tub = False
#             break
#     if tub:
#         print(son, end=" ")
# 2-masala
# for i in range (1, 11 ):
#     print(i, end=" ")
# ---------------------------
# for i in ("Python"):
#     print(i)
# ------------------------------------------
# talabalar= [ "akbar","sanobar","holida","birav","palonkas"]
# for i in range (len(talabalar)):
#     print(f"{i + 1 }: {talabalar[i]}")
#
# --------------------------------------------------------------------

# ozim yazganim
# for i in range (1, 11):
#     print("1 dan 10 gacha sonlar")
#     print(i)
# 2-m
# print("Dostlarim : ")
# ismlar = ["Ali", "Vali", "Hasan", "Malika", "Zuhra"]
# for i in ismlar:
#     print(f"Salom: {i}")
# 3-m
# print("1 Dan 100 gacha juft sonlar")
# for i in range (1,101):
#     if i % 2 == 0 :
#         print(i)
# 4-m
# i = 0
# for son in range(1, 51):
#     i += son
# print("1 dan 50 gacha sonlar yig'indisi =", i)
# 5-m
# matn=input("matn kiriting : ")
# qiymat = 0
# for i in matn:
#     qiymat += 1
# print("uzunligi",qiymat)
# 6-m
# print("1 dan 50 gacha 3 ga bolinadigan sonlar :")
# ozgaruv= 0
# for i in range (1 , 51):
#     if i % 3 == 0:
#         ozgaruv += 1
#         print(i, end=" ")
# print(f"Jami {ozgaruv},ta son ")
# 7-m
# matn = input("Matn kiriting: ")
# unlilar = "aeiouаеёиоуыэюя"
# soni = 0
# for belgi in matn.lower():
#     if belgi in unlilar:
#         soni += 1
# print("Jami unli harflar:", soni, "ta")
# 8-m
# sonlar = [23, 67, 12, 89, 45, 34, 91, 56, 78]
# katta = sonlar[0]
# for son in sonlar:
#     if son > katta:
#         katta = son
# print("Listdagi eng katta son:", katta)
# 9-m
# n = input("son kiriting = ")
# yigindi = 0
# for raqam in n :
#     if raqam.isdigit():
#         yigindi = yigindi + int(raqam)
# print(f"{n} raqamlar yigindisi : { yigindi }")
# 10-m
# n = int(input("son kiriting = "))
# fakt = 1
# sum  = 0
# for n in range(1, n+1):
#     fakt  += 1
#     sum = sum + fakt
# print(sum)
# 11-m
# print("MULTIPLIKATSIYA JADVALI")
# print("=" * 60)
# print("    ", end="")
# for i in range(1, 11):
#     print(f"{i:4}", end="")
# print()
# print("—" * 60)
# for i in range(1, 11):
#     print(f"{i:2} |", end="")
#     for j in range(1, 11):
#         print(f"{i*j:4}", end="")
#     print()
#
# 12-masaala
# n = int(input("Piramida balandligini kiriting = "))
# print("⭐ YULDUZLI PIRAMIDA ⭐")
#
# for i in range(1, n + 1):
#     print(" " * (n - i) + "⭐" * (2*i - 1))
# 13-m
# a, b = 0, 1
# print("Fibonachchining birinchi 10 ta soni:")
# for i in range(10):
#     print(a, end=" ")
#     a, b = b, a + b
# 14-m
# print("1 dan 100 gacha tub sonlar:")
# primes = []
# for son in range(2, 101):
#     tub = True
#     for d in range(2, son):
#         if son % d == 0:
#             tub = False
#             break
#     if tub:
#         primes.append(son)
# print(*primes)
# print("Jami:", len(primes), "ta tub son")
#
# 15-m
# print("RAQAMLI SOAT SIMULYATORI")
# print("=" * 40)
#
# count = 0
# for h in range(24):
#     for m in range(60):
#         for s in range(60):
#             print(f"{h:02}:{m:02}:{s:02}")
#             count += 1
#
# print("Jami:", count, "ta vaqt")


# 1- for loop
# for i in range (1,11):
#     print(i,end= " ")
# 2-m
# for i in ("Python"):
#     print("-", i)
# 3-m
# ismlar = ["Ali", "Vali", "Dilnoza", "Madina", "Sobir"]
# tartib = 1
# for ism in ismlar:
#     print(f"{tartib}. {ism}")
#     tartib += 1
# 4-m
# for i in range (1,21):
#     if i % 2 == 0:
#         print(i, end=" ")
# 5-m
# yigindi = 0
# for son in range(1, 51):
#     yigindi += son
# print("1 dan 50 gacha yig'indi:", yigindi)
# 6-m
# n=0
# for i in range(1, 101):
#     if i % 3 == 0 :
#         print(i, end=" ")
#         n += 1
# print("\njami:",n,"ta toq son topildi")
# 7-m
# matn = "Python dasturlash juda qiziqarli va foydali"
# unlilar = "aeiouAEIOU"
# sana = 0
# for belgi in matn:
#     if belgi in unlilar:
#         sana += 1
# print("Matn:", matn)
# print("Unli harflar soni:", sana)
# 8-m
# sonlar = [45, 12, 89, 34, 67, 23, 91, 56, 78]
# eng_katta = sonlar[0]
# for son in sonlar:
#     if son > eng_katta:
#         eng_katta = son
# print("Eng katta son:", eng_katta)
# 9-m
# sonlar = [34, 12, 89, 5, 67, 23, 91, 45]
# yigindi = 0
# maksimum = sonlar[0]
# minimum = sonlar[0]
# for son in sonlar:
#     yigindi += son
#     if son > maksimum:
#         maksimum = son
#     if son < minimum:
#         minimum = son
# ortacha = yigindi / len(sonlar)
# print("Sonlar:", sonlar)
# print("Yig'indi:", yigindi)
# print("Maksimum:", maksimum)
# print("Minimum:", minimum)
# print("O'rtacha:", ortacha)



# 1-m
# parol = int(input("TELEFON PAROLINI KIRITING parol 4 talik raqam bolsin  = "))
# if parol >0 and parol < 9999 :
#     if parol == 7777:
#         print("Togri parol : 7777")
#     else:
#         print("Parol hato qayta urining !!!!")
# else:
#     print("Parol manfiy bolmasligi kerak yoki parolga 4 talik yozmagansiz !!!")

# 2-m
# for i in range (1,11):
#     print(i)
# 3-m
# nums = [1, 2, 3, 4]
# m = 0
# for i in nums :
#     m += i
#     print(f"jami = {m}")

# nums = [1, 2, 3, 4]
# m = sum(nums)
# print("jami =", m)




# i = 1
# while   i < 20 :
#     if i % 2 == 0 :
#         print(i)
#     i += 1

# summa =0
# x = 1
#
# while x < 21 :
#     summa += x
#     x += 1
# else:
#     print(f"sikl tugadi")
#     print(f"Summa :{summa}")

# def hello():
#     print("Assalomu Alaykum , Shohjaxon!")
# hello()
#
# nums = [12, 5, 7, 24, 11, 30]
#
# juftlar = []
#
# for i in nums:
#     if i % 2 == 0:
#         juftlar.append(i)
#
# print(juftlar)

# def salomlashish(ism,fam):
#     helo = f"Assolom alaykum hurmatli: {ism}, {fam} jamoamizga hush kelibsiz"
#     return helo
# ism = input("ISM :").title()
# fam = input("FAMILIYA :").title()
# print(salomlashish(ism,fam))

# def hisoblagich(x,y,belgi):
#     if belgi == "+":
#         return x + y
#     elif belgi == "-":
#         return x - y
#     elif belgi == "*":
#         return x * y
#     elif belgi == "/":
#         return x / y
#     elif belgi == "%":
#         return x % y
#     elif belgi == "**":
#         return x**y
#     elif belgi == "//":
#         return x//y
#     elif belgi == "✓":
#         return
#     else:
#         return f"qiymatda xatolik "
# x = int(input("X: "))
# y = int(input("Y: "))
# belgi = input("belgi: ")
# print(hisoblagich(x,y,belgi))
# Vazifa 1: Ikki sondan kattasini qaytaruvchi funksiya.

# Vazifa 2: Matnni teskari qilib qaytaruvchi funksiya.

# Vazifa 3: Matnning har bir so'zini katta harf bilan boshlaydigan funksiya.

# Vazifa 4: Matnning palindrom ekanligini tekshiruvchi funksiya.


# def student(score):
#     subjects = ['matsh','informatika','english']
#     if score >= 60 :
#         print(
#             'tabriklaymiz , siz otdingiz '
#         )
#     else:
#         print('Afsus, qayta topshiring.')
# score = int(input("sbalingizni kiriting = "))


# def sum_men(a,b):
#     return a+b
# sum = int (input("son kiriting :  "))
# sum2 = int (input("son kiriting :  "))
# print(sum_men(sum,sum2))


# kvadrat = lambda x: x ** 2
# print(kvadrat(5))  # Natija: 25
#
# sonlar = [1, 2, 3, 4]
# kvadratlar = list(map(lambda x: x ** 2, sonlar))
# print(kvadratlar)  # Natija: [1, 4, 9, 16]
# def bolish(a,b):
#     try:
#         natija = a/b
#     except ZeroDivisionError:
#         return "nolga bolish mumkin emas "
#     else:
#         return natija
# print(bolish(10,2))
# print(bolish(10,0))
# def foktoriol(n):
#     if n == 0 :
#         return 1
#     else:
#         return n * foktoriol(n-1)
# print(foktoriol(5))

# x=10 # global ozgaruvchi
# def funksiya ():
#     y= 5  # lokal ozgaruvchi
#     print(x)
#     print(y)
# funksiya()
# print(x)

# def kvadrat (son):
#     return son **2
# n = int(input("son kiritng kvadiratini chiqaramiz !! = "))
# print(kvadrat(n))

# def min_sonlar(sonlar):
#     return min(sonlar), max(sonlar)
# kichik, katta = min_sonlar([1,2,3,4,5,6,7,])
# print(f"eng kichik : {kichik}, eng katta : {katta}")

# def malumot(**kwargs):
#     for kalit, qiymat in kwargs.items():
#         print(f"{kalit}: {qiymat}")
#
# malumot(ism="Ali", yosh=10, shahar="Toshkent")
# Natija:
# ism: Ali
# yosh: 10
# shahar: Toshkent

# def yigindi(*sonlar):
#     return sum(sonlar)
# print(yigindi(1,2,3,4,5,6))
# print(yigindi(4,5,6,7,8,9))

# 1-masala
# def kvadrat(sonlar):
#     son=sonlar**2
#     return son
# n = int(input("son kiriting = "))
# print(kvadrat(n))
# 2-masala
# def takrorlash(matn,n):
#     return matn *n
# matn = input("matn kiriting  = ")
# n = int(input ("necha marta takrorlansin = "))
# print(takrorlash(matn,n))
# 3-masala
# def juf_toq(son):
#     if son % 2 == 0 :
#         return "juft"
#     else:
#         return "toq"
# son = int(input("sonni kiriting  = "))
# print(f"son {son} , bu son ---> {juf_toq(son)}")
# 4-masala
# def yigindi (a,b):
#     n = a+b
#     return n
# a = int(input("a ni kiriting = "))
# b = int(input("b ni kiriting = "))
# print(yigindi(a,b))
# 5-masala
# def harf(matn):
#     hisob= 0
#     for harf in matn :
#         hisob += 1
#     return f"uzunlik {hisob}"
# matn = input("matn kieiting = ")
# print(harf(matn))
# 6-maslaa
# def mus_manf(son):
#     if son < 0 :
#         return "manfiy "
#     elif son == 0 :
#         return "neytral"
#     else:
#         return "musbat"
# son = int(input("son kiriting  = "))
# print(mus_manf(son))
# 7-masala
# def modul(son):
#     n = abs(son)
#     return n
# son =int(input("son kiriting modulda chiqadi : "))
# print(modul(son))
# 8-masala
# def teskari (matn):
#     n = matn[::-1]
#     return n
# matn = input("matn kiriting = ")
# print(teskari(matn))
# 2- modl\
# 1-m
# def foktoriol(m):
#     if m == 0 or m == 1  :
#         return 1
#     else:
#         return m * foktoriol(m-1)
# print(foktoriol(5))
# 2-m
# def yigindi (son):
#     yigindi = 0
#     for son in son:
#         if son %2 == 0 :
#             yigindi += son
#     return yigindi
# royxat = [1,2,4,6,8]
# print(yigindi(royxat))
# 3-m
# def unlilar_soni(matn):
#     if matn == "":
#         return 0
#     birinchi = 1 if matn[0].lower() in "aeiou" else 0
#     return birinchi + unlilar_soni(matn[1:])
# n = input("matn kiriting = ")
# print(unlilar_soni(n))
# 4-m
# def daraja (son):
#     n = son **(son1)
#     return n
# son =int(input("sonni kiriting = "))
# son1 =int(input("nechanchi daraja ? : "))
# print(daraja (son))
# 5-m
# def katta(element):
#     return max(element)
# n = int(input("1-son = "))
# m = int(input("2-son = "))
# l = int(input("3-son = "))
# element = [n, m, l]
# print(katta(element))
# 6-masala
# def juf_toq(son):
#     if son % 2 == 0 :
#         return "juft"
#     else:
#         return "toq"
# son = int(input("sonni kiriting  = "))
# print(f"son {son} , bu son ---> {juf_toq(son)}")
# 7-m
# def fib(n):
#     if n == 0:
#         return 0
#     if n == 1:
#         return 1
#     return fib(n - 1) + fib(n - 2)
# print(fib(6))
# 1-m
# def tub(son):
#     if son <= 1:
#         return f"{son} tub emas"
#     for i in range(2, son):
#         if son % i == 0:
#             return f"{son} tub emas"
#     return f"{son} tub"
# n = int(input("sonni kriting = "))
# print(tub(n))
# # 2-m
# def salom(ism):
#     return f" salom dostim, {ism}"
# ism=input("ism kiritng = ")
# print(salom(ism))
# 3-m
# def katta(son):
#     if son1>son2:
#         return f"kattasi {son1}"
#     elif son1<son2:
#         return f"kattasi {son2}"
#     else:
#         return "sonlar teng"
# son1=int(input("son 1 = "))
# son2=int(input("son 2 = "))
# print(katta(son1))
# 4-m
# def teskari(matn):
#     return matn[::-1]
# matn = input("salom matn kiriting = ")
# print(teskari(matn))
# 5-m


# 12-mmmm
# def salom(ism):
#     if ism == "":
#         return 0
#     else:
#         return f"Salom {ism}, jamoamizga hush kelibsan "
# ism= input("ismingizni kiriting = ")
# print(salom(ism))
# 2-m
# def kattasi(son):
#     if son1 > son2 :
#         return f"{son1} ,kattasi"
#     elif son1 < son2 :
#         return f"{son2} ,kattasi"
#     else:
#         return f"{son1} == {son2} ,teng"
# son1 = int(input("son1 kiriting ="))
# son2 = int(input("son2 kiriting ="))
# print(kattasi(son1))
# 3-m
# def teskari(matn):
#     if matn == "":
#         return 0
#     else:
#         return matn[::-1]
# matn = input("matn kiriting : ")
# print(teskari(matn))
# 4-m
# def yigindi(son):
#     return son1 + son2 +son3
# son1 =int(input("son1="))
# son2 =int(input("son2="))
# son3 =int(input("son3="))
# print(yigindi(son1))
# 5-m
# def katta(harf):
#     if harf == "":
#         return 0
#     else:
#         return harf.title()
# harf = input("matn kiriting = ")
# print(katta(harf))
# # 6-m
# def tub(son):
#     if son <= 1:
#         return f"{son} tub emas"
#     for i in range(2, son):
#         if son % i == 0:
#             return f"{son} tub emas"
#     return f"{son} tub"
# n = int(input("sonni kriting = "))
# print(tub(n))
#1-masala
# def salomlash(ism,fam):
#    text = f"Assalomu alaykum hurmatli {ism} {fam}, jamoamizga xush kelibsiz!"
#    return text
# ism = input("Ismingizni kiriting:  ").title()
# fam = input("Familyangizni kiriting: ").title()
# print(salomlash(ism, fam))




#2-masala

# def maksimal(royxat):
#     if len(royxat) == 1:
#         return royxat[0]
#     else:
#         return royxat[0] if royxat[0] > maksimal(royxat[1:]) else maksimal(royxat[1:])
#
#
# print(maksimal([4, 8, 2, 15, 7]))





##3-msala
# def teskari_matn(matn):
#     return matn[::-1]
# print(teskari_matn("salom"))




# # 4 masala
# def hisoblash(x,y,belgi):
#     if belgi  == "+":
#         return x + y
# x=int(input("X ni kiriting:"))
# y=int(input("Y ni kiriting:"))
# belgi=input("BELGI ni kiriting:")
# print(hisoblash(x,y,belgi))
#





#5-masala


# def chiroyli_matn(matn):
#     if not matn:
#         return ""
#     natija = ""
#     yangi_soz = True
#     for harf in matn:
#         if yangi_soz:
#             natija += harf.upper()
#             yangi_soz = False
#         else:
#             natija += harf.lower()
#         if harf == " ":
#             yangi_soz = True
#     return natija
# print(chiroyli_matn("salom dunyo"))




#6 -masala
# def juftmi(x):
#        if x % 2 == 0:
#            return f"javob: juft"
#        elif x % 2 == 1:
#            return f"javob: toq"
# x = int(input("X ni kiriting:"))
# print(juftmi(x))



# ##7-masala
# def harf_sanash(matn):
#     lugat={}
#     for harf in matn: lugat[harf]=lugat.get(harf,0)+1
#     return lugat
# print(harf_sanash("hello"))
# print(harf_sanash("python"))




# 8-masala
# def palindrommi(matn):
#      return matn==matn[::-1]
# print(palindrommi("abba"))
# print(palindrommi("level"))
# print(palindrommi("python"))
# print(palindrommi("1221"))




#9-masala
# def kvadrat(son):
#     x = son ** 2
#     return x
# x = int(input("Sonni kiriting:"))
# print(f"{x} sonining kvadrati: {kvadrat(x)}")



 ##10-masala
# def musbat_sonlar(sonlar): return [x for x in sonlar if x>0]
# print(musbat_sonlar([1,-2,3,-4,5]))
# print(musbat_sonlar([-5,-3]))
# print(musbat_sonlar([5,10,15]))



#11-masala

# def faktorial(n):
#
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * faktorial(n -1)
# print(faktorial(5))




 ##11-masala
# def faktorial(son):
#     natija=1
#     for i in range(1,son+1): natija*=i
#     return natija
# print(faktorial(5))
# print(faktorial(1))
# print(faktorial(10))
# ##12-masala
# def lugat_birlash(lugat1,lugat2):
#     for k in lugat2: lugat1[k]=lugat2[k]
#     return lugat1
# print(lugat_birlash({'a':1,'b':2},{'c':3,'d':4}))
# print(lugat_birlash({'a':10},{'a':20,'b':30}))
# ##13-masala
# def fibonacci(n):
#     ketma_ketlik=[0,1]
#     for i in range(n-2): ketma_ketlik.append(ketma_ketlik[-1]+ketma_ketlik[-2])
#     return ketma_ketlik[:n]
# print(fibonacci(10))
# print(fibonacci(5))
# print(fibonacci(1))
# ##14-masala
# def tekisla(ichki_list):
#     natija=[]
#     for el in ichki_list:
#         if type(el)==list: natija+=tekisla(el)
#         else: natija.append(el)
#     return natija
# print(tekisla([1,[2,3],[4,[5,6]]]))
# print(tekisla([[1,2],[3,[4,5]]]))
# ##15-masala
# def anagrammi(s1,s2): return sorted(s1)==sorted(s2)
# print(anagrammi("listen","silent"))
# print(anagrammi("hello","world"))
# print(anagrammi("abc","cba"))
# ##16-masala
# def dublikat_ochir(lst):
#     natija=[]
#     for x in lst:
#         if x not in natija: natija.append(x)
#     return natija
# print(dublikat_ochir([1,2,3,3,4,5,5]))
# print(dublikat_ochir(['a','b','a','c']))
# ##17-masala
# def eng_kop_takror(lst):
#     m=lst[0]; c=lst.count(m)
#     for x in lst:
#         if lst.count(x)>c: m=x; c=lst.count(x)
#     return m
# print(eng_kop_takror([1,2,3,3,3,2]))
# print(eng_kop_takror(['a','b','a','a']))
# ##18-masala
# def zip_birlash(ro_yxat1,ro_yxat2):
#     natija=[]
#     for i in range(min(len(ro_yxat1),len(ro_yxat2))): natija.append((ro_yxat1[i],ro_yxat2[i]))
#     return natija
# print(zip_birlash(["Ali","Vali","Hasan"],[20,21,19]))
# ##19-masala
# def yigindi_son(n):
#     natija=0
#     for i in range(n+1): natija+=i
#     return natija
# print(yigindi_son(1000000))
# ##20-masala
# def fib_gen(n):
#     a,b=0,1
#     for _ in range(n): yield a; a,b=b,a+b
# for x in fib_gen(10): print(x,end=" ")
# print()
# ##21-masala
# def merge_sort(lst):
#     if len(lst)<=1: return lst
#     m=len(lst)//2
#     chap=merge_sort(lst[:m])
#     ong=merge_sort(lst[m:])
#     natija=[]; i=j=0
#     while i<len(chap) and j<len(ong):
#         if chap[i]<ong[j]: natija.append(chap[i]); i+=1
#         else: natija.append(ong[j]); j+=1
#     return natija+chap[i:]+ong[j:]
# print(merge_sort([64,34,25,12,22,11,90]))
# ##22-masala
# fib_xotira={}
# def fib_mem(n):
#     if n in fib_xotira: return fib_xotira[n]
#     if n<=1: return n
#     fib_xotira[n]=fib_mem(n-1)+fib_mem(n-2)
#     return fib_xotira[n]
# print(fib_mem(50))
# print(fib_mem(70))


# 1-m
# a=5
# b=10
# print("A:",a+5)
# print("B:",b-5)
#

try:

except Exception as e:
print(f"xatolik yuzaga keldi!\nXato: {e}")











