# This example serves to define the term `refactoring`

# First, a messy calculation script (no functions/modules):
total = 0
for i in range(10):
    if i % 2 == 0:
        total += i * 2
    else:
        total += i - 1
average = total / 10

# %%

# now lets refactor one part of it to extract a function
def adjust_value(value: int) -> int:
    if value % 2 == 0:
        return value * 2
    return value - 1

total = 0
for i in range(10):
    total += adjust_value(i)
average = total / 10

