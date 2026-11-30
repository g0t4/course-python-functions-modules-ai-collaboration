# This example serves to define the term `refactoring`

# First, a messy calculation script (no functions/modules):

x = 4
y = 7
z = 2

result = x * 3 + y - z
result = result * 2
if result > 10:
    result = result / 2
else:
    result = result + 1
temp = result * 10
temp = temp - 5
final = temp / 3
print(final)

# %% 

# now lets refactor one part of it to extract a function
def calculate_result(x: int, y: int, z: int) -> float:
    result = x * 3 + y - z
    result = result * 2
    if result > 10:
        result = result / 2
    else:
        result = result + 1
    temp = result * 10
    temp = temp - 5
    return temp / 3

print(calculate_result(x, y, z))



