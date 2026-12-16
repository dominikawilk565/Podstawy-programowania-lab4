def Fibonacci(n):
    if n<0:
        raise ValueError ("n musi być dodatnie")
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return Fibonacci(n-1) + Fibonacci(n-2)
try:
    n=int(input("Podaj który wyraz ciągu Fibonacciego chcesz znaleźć: "))
    print(Fibonacci(n))
except ValueError as e:
    print("Błąd: ",e)