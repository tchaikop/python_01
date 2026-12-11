a = [1,2,3,['a','b','c']]
print(a)
print(a[3])
print(a[3][1])

b = [1,2,3]

print(b*3)
print(len(b))
b[1] =20
print(b)

del b[1]
print(b)
b.append(100)
print(b)

b.append([20,30])
print(b)

list01 = [3,56,30,10,22]
list01.sort()  #원본이 변화가된다
print(list01)

list02 = ['kor','jan','chn','usa']
list02.sort()  #알파벳 순서로정렬
print(list02)  #원본이 바꾼다는것을 반드시 알아야 한다

list01.sort(reverse=True)
print(list01)

list03 = [20,30,70,40]
list03.reverse() #리스트의 순서 뒤집기

print(list03)

list04 = [10,40,50,80]  #해당값이 많으면 첫번째 값만 나온다
print(list04.index(40)) #해당값을 리스트에서 찾아서 인덱스값을 반환

list04.insert(2,30)#원하는 위치에 원하는 값을 추가->인덱스 사용
print(list04)

list04.remove(40) #차음 나온 값이 삭제 된다

print(list04)

list05 = [10, 40, 30, 50, 80]
print(list05.pop())
print(list05)
print(list05.pop(2))
print(list05)




