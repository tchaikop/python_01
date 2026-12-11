dic01 = {'국어':80,'영어':75,'수학':55}
print((dic01['국어']+dic01['영어']+dic01['수학'])/3)

a = 13

if a%2 == 0:
     print("짝수 입니다")
else:
    print("홀수 입니다")

pin = "881120-1068234"
yyyymmdd = 881120
num = 1068234
print(pin[:6])
print(pin[7:])

print(pin[7])

a="a:b:c:d"
b = a.replace(':','#')
print(b)

a = [1,3,5,4,2]
a.sort()
print(a)
a.sort(reverse=True)
print(a)

a = ['life','is','too','short']
result = " ".join(a)
print(result)

a = (1,2,3)
a = a +(4,)
print(a)

a = {'A':90, 'B':80,'C':70}
result =a.pop('B')
print(a)
print(result)
