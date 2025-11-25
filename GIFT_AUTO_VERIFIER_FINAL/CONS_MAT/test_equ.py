from sympy import symbols, simplify

def simplify_equation(binary_vector, variables, nonlinear_terms, known_values):
    # Create symbolic variables
    var_symbols = symbols(variables)
    
    # Construct the equation from binary vector
    equation = 0
    for i, include in enumerate(binary_vector):
        if include:
            equation += nonlinear_terms[i]

    # Substitute known values
    simplified_eq = equation.subs(known_values)
    
    # Simplify the result
    concise_form = simplify(simplified_eq)
    return concise_form

# Example usage:
# Binary vector indicates active terms
binary_vector = [1, 1, 1, 0]  

# Variables and nonlinear terms
variables = ['x1', 'x2', 'x3']
nonlinear_terms = [symbols('x1'), symbols('x2'), symbols('x1 * x3'), symbols('x2**2')]

# Known values
known_values = {'x1': 1, 'x3': 0}

# Get concise form
concise_eq = simplify_equation(binary_vector, variables, nonlinear_terms, known_values)
print(concise_eq)
