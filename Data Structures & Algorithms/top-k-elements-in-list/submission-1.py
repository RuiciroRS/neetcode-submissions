class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            count[num] = 1 + count.get(num, 0)
        
        for num, c in count.items():
            freq[c].append(num)
        
        res = []

        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res

        #Explicacion:
        """
        Itero los numeros obteniendo su conteo.
        Hago una matriz de frecuencias entonces tengo maximo n elementos unicos
        Digamos acabo con freq[3] = [1, 2, 3] -> elementos con 3 freqs
        Itero en orden inverso hasta llenar k numeros en el resultado.
        """
