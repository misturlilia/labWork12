n = int(input("Вкажіть значення n: "))

def f_calculation(n):
    if n == 1:
        return 1 / (1 + 1/2)
    
    return 1 / (n + f_calculation(n-1))

print(f_calculation(n))