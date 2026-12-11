score = 80

if score > 70:
    print("통과")
    print("축하")
else:
    print("불통")
    print("안타깝다")

math = 70
kor = 80

if math >=60 and kor >= 70:
    print("통과")
else:
    print("불통")

if score >= 90:
    print("수")
elif score >= 80:
    print("우")
elif score >= 70:
    print("미")
else:
    print("양")

day = "월요일"

match day:
    case "월요일":
        print("월요일")
    case "화요일":
        print("화요일")
    case "수요일":
        print("수요일")
    case _:
        print("잘못")


score = 65

if 50<=score<70:
    print("우수상")

num =0

while num < 5:
    num +=1
    print(num)

number = input("좋아하는 숫자를 입력하세요")
print(int(number)+23)
print(type(number))




