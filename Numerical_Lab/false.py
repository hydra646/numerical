def false_position(f, a, b, tol=1e-6, max_iter=100):
    if f(a) * f(b) >= 0:
        print("Invalid interval! f(a) and f(b) must have opposite signs.")
        return None
    
    print("Iter\t a\t\t b\t\t c\t\t f(c)")
    
    for i in range(1, max_iter + 1):
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))
        fc = f(c)
        
        print(f"{i}\t {a:.6f}\t {b:.6f}\t {c:.6f}\t {fc:.6f}")
        
        if abs(fc) < tol:
            print("\nRoot found:", c)
            return c
        
        if f(a) * fc < 0:
            b = c
        else:
            a = c
    
    print("\nMaximum iterations reached.")
    return c


def get_initial_interval(f):
    while True:
        try:
            a = float(input("Enter initial guess a: "))
            b = float(input("Enter initial guess b: "))
        except ValueError:
            print("Please enter numeric values.")
            continue

        if a == b:
            print("a and b must be different.")
            continue

        if f(a) * f(b) >= 0:
            print("Invalid interval. f(a) and f(b) must have opposite signs. Try again.")
            continue

        return a, b


# Define function
def f(x):
    return x**3 - x - 2

# Dynamic initial guesses
a, b = get_initial_interval(f)

root = false_position(f, a, b)