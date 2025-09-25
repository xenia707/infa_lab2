def fibonacci(n):
    if not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 0:
        raise ValueError("n не может быть отрицательным")
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        fib_list = [0, 1]
        a, b = 0, 1
        for _ in range(2, n):
            a, b = b, a + b
            fib_list.append(b)
        return fib_list
def bubble_sort(arr):
    if not isinstance(arr, list):
        raise TypeError("Входные данные должны быть списком")
    
    for item in arr:
        if not isinstance(item, (int, float)):
            raise TypeError("Все элементы списка должны быть числами")
    
    n = len(arr)
    for i in range(n-1):
        for j in range(n-1-i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
def eratosthenes(n):
    if not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 2:
        return []
    pre_primes = []
    for i in range(n):
        pre_primes.append(i)
    pre_primes[1] = 0
    for i in range(2, n):
        if pre_primes[i]:
            for j in range(2*i, n, i):
                pre_primes[j] = 0
    primes = []
    for number in pre_primes:
        if number:
            primes.append(number)
    return primes
fib = fibonacci(10)
sort = bubble_sort([2,5,4,3])
erato = eratosthenes(3)
print(fib)
print(sort)
print(erato)