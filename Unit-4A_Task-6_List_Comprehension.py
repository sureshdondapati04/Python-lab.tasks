# Squares of numbers from 1 to 10
squares = [x * x for x in range(1, 11)]

# Squares of even numbers from 1 to 10
even_squares = [x * x for x in range(1, 11) if x % 2 == 0]

print("Squares:", squares)
print("Even number squares:", even_squares)
