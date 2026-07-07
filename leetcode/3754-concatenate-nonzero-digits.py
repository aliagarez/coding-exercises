""" class Solution:
    def sumAndMultiply(self, n: int) -> int:
        n = str(n)
        list = []
        sum = 0

        for i in n:
            if int(i) != 0:
                list.append(i)
                sum += int(i)
        x = int("".join(list)) * sum

        return x
"""
n = str(10000)
list = []
sum = 0

for i in n:
    if int(i) != 0:
        list.append(i)
        sum += int(i)
x = int("".join(list)) * sum

print(x) # en leetcode se retorna porque es una función
