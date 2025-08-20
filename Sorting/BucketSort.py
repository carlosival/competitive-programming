class BucketSort:

    def BucketSortImp1(self, arr):
        # Normalizar los elementos en el rango [0, 1]
        max_val = max(arr)
        arr_normalized = [num / max_val for num in arr]


        # Crear una lista de "botes" vacíos
        n = len(arr)
        buckets = [[] for _ in range(n)]

        # Distribuir los elementos en los botes
        for num in arr_normalized:
            index = int(num * (n - 1))  # Calcular el índice del bote para el elemento
            buckets[index].append(num)   # Agregar el elemento al bote correspondiente

        # Ordenar cada bote individualmente (usando Insertion Sort en este caso)
        for bucket in buckets:
            self.insertion_sort(bucket)

        # Concatenar los botes ordenados para obtener el arreglo ordenado final
        result = []

        for bucket in buckets:
            result.extend(bucket)

        # Desnormalizar los elementos en el rango original
        result = [int(num * max_val) for num in result]
        return result


    def bucketSortImp2(self, array):
            bucket = []
            for i in range(len(array)):
                bucket.append([])
            
            for j in array:
                index_b = int(10 * j) # Importante en bucket sort conocer el rango de tus valores
                bucket[index_b].append(j)
            
            for i in range(len(array)):
                bucket[i] = sorted(bucket[i])
            
            k = 0
            for i in range(len(array)):
                for j in range(len(bucket[i])):
                    array[k] = bucket[i][j]
                    k += 1
            return array

    
    def insertion_sort(self, arr):
        # Implementación simple de Insertion Sort
        for i in range(len(arr)):
            j = i     
            while j > 0 and arr[j] < arr[j-1]:
                # swap
                tmp = arr[j-1]
                arr[j-1] = arr[j]
                arr[j] = tmp

                j-=1