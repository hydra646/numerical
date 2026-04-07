def secant_method(f, x0, x1, tol=1e-6, max_iter=100):
    print("Iter\t x0\t\t x1\t\t x2")
    
    for i in range(max_iter):
        if f(x1) - f(x0) == 0:
            print("Division by zero error")
            return None
        
        x2 = x1 - (f(x1)*(x1 - x0)) / (f(x1) - f(x0))
        
        print(f"{i+1}\t {x0:.6f}\t {x1:.6f}\t {x2:.6f}")
        
        if abs(x2 - x1) < tol:
            print("\nRoot:", x2)
            return x2
        
        x0, x1 = x1, x2
    
    print("Max iterations reached")
    return x2


def get_initial_guesses():
    while True:
        try:
            x0 = float(input("Enter initial guess x0: "))
            x1 = float(input("Enter initial guess x1: "))
        except ValueError:
            print("Please enter numeric values.")
            continue

        if x0 == x1:
            print("x0 and x1 must be different.")
            continue

        return x0, x1


# Define function
def f(x):
    return x**3 - x - 2

# Dynamic initial guesses
x0, x1 = get_initial_guesses()

# Call secant method
root = secant_method(f, x0, x1)

print("Approximate root:", root)