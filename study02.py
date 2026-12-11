str1 = "korea fighting!!!"

print(str1[0:5])
print(str1[:5]) #[0:5]

print(str1[6:])
print(str1[:])

str2 = "홍길동"

print("나의 이름은 %s입니다" %str2)

age = 27
print("나의 이름은 %s이고, 나이는 %d입니다" %(str2,age))

print(f"나의 이름은 {str2}이고 나이는{age}입니다")

height = 150.6
print(f"나의 키는 {height:.2f}cm 입니다")
