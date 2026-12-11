dic01 ={1:'a',2:'b',3:'c'}

print(dic01[1])

dic01[4] = 'd'

print(dic01)

dic01['name'] = '홍길동'

print(dic01)

dic01['score'] = [90,80,71]
print(dic01)

del dic01['score']
print(dic01)

dic01[1] = 100
print(dic01)

dic02 = {1:'a',1:'b',1:'c'}
print(dic02)

print(dic01.keys())
print(dic01.values())
dic01.keys() # key만은 모아서 객체 형태로 반환

keyList = list(dic01.keys())
print(keyList)

list01 =[1,2,3]
list01.clear()
print(list01)

if 1 in dic01:
    print("1이 존재합니다")
else:
    print("1이 존재하지 않는다")

dic05 = {1: 'a', 2: 'b', 3: 'c'}
print(dic05.get(3))
print(dic05.get(5))

list02 = [1,2,3]
print(list02[4])  #out of range 오류 발생



