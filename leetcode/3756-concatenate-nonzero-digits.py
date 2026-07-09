import sys
sys.set_int_max_str_digits(0)
from typing import List

class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:

        final_list = [] #Lista final para imprimir

        if s == "0": #Atrapa el caso de cadena "0"
            return [0]

        for sublist in queries: #Itera cada sublista para obtener los índices
            digitos = [] #Lista para guardar el número sin digitos 0
            sum = 0 #Inicializa variable de suma
            sub = sublist #Separa la sublista
            substring = s[sub[0]:sub[1]+1] #Crea la subcadena en base a los índices del querie

            for n in substring: #Por cada elemento en la subcadena
                if int(n) != 0: #Verifica si es diferente de 0
                    digitos.append(n) #Lo guarda en la lista
                    sum += int(n) #Lo agrega a la sumatoria
            if not digitos:
                final_list.append(0)
            else:
                x = int(("".join(digitos)))*sum #Une los elementos de la lista para formar un solo número y lo
                                                #multiplica por la sumatoria
                x = x%(10**9 + 7)
                final_list.append(x) #Lo agrega a la lista final

        return final_list #Devuelve la lista final

sol = Solution()
s = "9876543210"
queries = [[0,9]]
print(sol.sumAndMultiply(s, queries))

