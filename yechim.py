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
# #7-masala
# matn = input("Matin kiriting: ").lower()
# unliharflar = "aeiouаеёиоуыэюя"
# matn1 = 0
# undosh = 0
# for matn in matn:
#     if matn.isalpha():
#         if matn in unliharflar:
#             matn1 += 1
#         else:
#             undosh += 1
# print(f"Unlilar: {matn1}")
# print(f"Undoshlar: {undosh}")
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




