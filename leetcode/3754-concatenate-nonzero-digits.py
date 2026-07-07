class Solution:
    def sumAndMultiply(self, n: int) -> int:
        n = str(n)
        list = []
        sum = 0
        
        if int(n) == 0:
            return 0
        else:
            for i in n:
                if int(i) != 0:
                    list.append(i)
                    sum += int(i)
            x = int("".join(list)) * sum

            return x
        
sol = Solution()
print(sol.sumAndMultiply(102030040))