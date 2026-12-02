def reverse_number(n):
    '''Возвращает целое число с цифрами в обратном порядке. Параметр n — неотрицательное целое число.'''
    rev = 0
    while n > 0:
        digit = n % 10
        rev = rev * 10 + digit
        n = n // 10
    return rev

def gcd(a, b):
    '''Возвращает наибольший общий делитель чисел a и b. Параметры a, b - целые неотрицательные числа.'''
    while b != 0:
        temp = b
        b = a % b
        a = temp
    return a

def is_prime(n):
    '''Возвращает ответ, является ли число простым. Параметр n - произвольное число.'''
    if n <= 1:
        return False
    d = 2
    while d*d <= n:
        if n % d == 0:
            return False
        else:
            d = d + 1
    return True

def fibonacci(n):
    '''Вычисляет n-е число Фибоначчи. Параметр n — индекс элемента (целое число, n >= 0).'''
    if n == 0:
        return 0
    prev = 0
    curr = 1
    i = 1
    while i < n:
        nxt = prev + curr
        prev = curr
        curr = nxt
        i += 1
    return curr

def max_increasing_len(arr):
    '''Находит максимальную длину непрерывного строго возрастающего подотрезка (arr[i] > arr[i - 1]). Параметр arr - список с числами'''
    if len(arr) == 0:
        return 0
    cur = 1
    best = 1
    i = 1
    while i < len(arr):
        if arr[i] > arr[i-1]:
            cur += 1
        else:
            cur = 1
        best = max(best, cur)
        i += 1
    return best

def sqrt_newton(n, eps=1e-6):
    '''Находит приближенное значение квадратного корня числа n. Параметр n - float, >= 0, eps - float, > 0'''
    if n == 0:
        return 0.0
    x = n/2
    while abs(x * x - n) > eps:
        x = 0.5 * (x + n / x)
    return x

def second_max(arr):
    '''Вовращает второй по величине элемент из списка. Параметр arr - список чисел'''
    if len(arr) < 2:
        return None
    m1 = float("-inf")
    m2 = float("-inf")
    i = 0
    while i < len(arr):
        if arr[i] > m1:
            m2 = m1
            m1 = arr[i]
        else:
            if m2 < arr[i] < m1:
                m2 = arr[i]
        i += 1
    return m2

def count_primes_up_to(n):
    '''Возвращает количество простых чисел в диапазоне от 2 до n. Параметр n - целое число'''
    cnt = 0
    num = 2
    while num <= n:
        is_p = True
        d = 2
        while d*d <= num and is_p:
            if num % d == 0:
                is_p = False
            else:
                d += 1
        if is_p:
            cnt += 1
        num += 1
    return cnt
