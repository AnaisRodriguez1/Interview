nums = [1,2,1,3,1]
count = {}

for num in nums:
    count[num] = count.get(num, 0) + 1

print(count)
print(count.get(4,"No Encontrado"))
print(count.pop(3)) #Retorna 1 al hacer pop
print(count)

#MULTIPLES CAMBIOS AL DICTIONARY
count.update({1:10000,4:5})
print(count)

print(count.keys())
print(count.values())
print(count.items())