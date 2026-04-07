def newton_raphson(f, df, x0, tol=1e-6, max_iter=100):
    
    print("Iter\t x_n\t\t f(x_n)")
    
    for i in range(1, max_iter + 1):
        fx = f(x0)
        dfx = df(x0)
        
        if dfx == 0:
            print("Derivative is zero. Method fails.")
            return None
        
        x1 = x0 - fx / dfx
        
        print(f"{i}\t {x0:.6f}\t {fx:.6f}")
        
        if abs(x1 - x0) < tol:
            print("\nRoot found:", x1)
            return x1
        
        x0 = x1
    
    print("\nMaximum iterations reached.")
    return x0


def get_initial_guess():
    while True:
        try:
            return float(input("Enter initial guess x0: "))
        except ValueError:
            print("Please enter a numeric value.")


# Define function
def f(x):
    return x**3 - x - 2

# Define derivative
def df(x):
    return 3*x**2 - 1


# Dynamic initial guess
x0 = get_initial_guess()

root = newton_raphson(f, df, x0)