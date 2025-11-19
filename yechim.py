# #1-masala
# sonlar=[1,2,3,4,5,6,7,8,9,10]
# for son in sonlar:
#     print(son)
# #2-masala
# print("Do'stlarim:")
# ismlar=['Ali','Vali','Hasan','Malika','Zuxraa']
# for ism in ismlar:
#     print(ism)
# #3-masala
# print("1 dan 100 gacha bo'lgan juft sonlar:")
# son = 0
# for son in range(2,101,2):
#     print(son)
# #4-masala
# son = 0
# for son1 in range(1,51):
#     son = son + son1
#     print(son)
# # 5-masala: Matn uzunligini topish
# matn = input("Matn kiriting: ")
# uzunlik = 0
# for belgi in matn:
#     uzunlik = uzunlik + 1
# print("Matn uzunligi:", uzunlik, "belgi")
#
# # 6-masala: 1–50 oralig'idagi 3 ga bo'linadigan sonlar
# print("\n1 dan 50 gacha 3 ga bo'linadigan sonlar:")
# sanoq = 0
# for son in range(1, 51):
#     if son % 3 == 0:
#         print(son)
#         sanoq = sanoq + 1
# print("Jami:", sanoq, "ta son")
#
# # 7-masala: Matndan unli harflar sonini topish
# matn = input("\nMatn kiriting: ")
# unlilar = "aeiouаеёиоуыэюя"
# sanoq = 0
# for belgi in matn.lower():
#     if belgi in unlilar:
#         sanoq = sanoq + 1
# print("Jami unli harflar:", sanoq, "ta")
#
# # 8-masala: Listdagi eng katta sonni topish
# sonlar = [23, 67, 12, 89, 45, 34, 91, 56, 78]
# eng_katta = sonlar[0]
# for son in sonlar:
#     if son > eng_katta:
#         eng_katta = son
# print("\nListdagi eng katta son:", eng_katta)
#
# # 9-masala: Sonning raqamlari yig'indisi
# son = input("\nSon kiriting: ")
# yigindi = 0
# for raqam in son:
#     if raqam.isdigit():
#         yigindi = yigindi + int(raqam)
# print("Raqamlar yig'indisi:", yigindi)
#
# # 10-masala: Faktorial hisoblash
# son = int(input("\nSon kiriting (faktorial): "))
# if son < 0:
#     print("Manfiy sonning faktoriali aniqlanmagan!")
# else:
#     fakt = 1
#     for i in range(1, son + 1):
#         fakt = fakt * i
#     print(son, "ning faktoriali =", fakt)
#
# # 11-masala: Multiplikatsiya jadvali 1–10
# print("\nMULTIPLIKATSIYA JADVALI")
# for i in range(1, 11):
#     for j in range(1, 11):
#         print(i * j, end="\t")
#     print()
#
# # 12-masala: Yulduzchalar piramidasi
# balandlik = int(input("\nPiramida balandligini kiriting: "))
# for qator in range(1, balandlik + 1):
#     print(" " * (balandlik - qator) + "*" * (2 * qator - 1))
#
# # 13-masala: Fibonachchi 10 ta soni
# print("\nFibonachchi ketma-ketligi:")
# a = 0
# b = 1
# for i in range(10):
#     print(a, end=" ")
#     a, b = b, a + b
#
# # 14-masala: 1–100 tub sonlar
# print("\n\n1 dan 100 gacha tub sonlar:")
# sanoq = 0
# for son in range(2, 101):
#     tub = True
#     for q in range(2, son):
#         if son % q == 0:
#             tub = False
#             break
#     if tub:
#         print(son, end=" ")
#         sanoq = sanoq + 1
# print("\nJami:", sanoq, "ta tub son")
#
# # 15-masala: Raqamli soat simulyatori
# print("\nRAQAMLI SOAT SIMULYATORI")
# sanoq = 0
# for soat in range(24):
#     for daqiqa in range(60):
#         for sekund in range(60):
#             print(f"{soat:02d}:{daqiqa:02d}:{sekund:02d}")
#             sanoq = sanoq + 1
# print("Jami:", sanoq, "ta vaqt")




