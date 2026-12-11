str1 = "korea japan"

print(str1.count("a")) # 문자열 안에서 a가 몇개 들었는지

str2 ="korea"
print("-".join(str2))

print(str1.find("a"))

print(str2.upper())
print(str2.lower())

str3 = "   Korea  "
print(str3.strip())
print(str3.lstrip())
print(str3.rstrip())

str4 = "Japan Fighting"
print(str4.replace("Japan","Korea"))

str5 = "kor jan chn usa"
#문자열을 나눠서 리스트
list1 =str5.split(" ")
print(list1)

str6 = "kor/jan/chn/usa"
list2 = str6.split("/")
print(list2)


