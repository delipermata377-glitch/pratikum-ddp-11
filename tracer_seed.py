import random

B = 96

random.seed(B)
print(random.randint(1, 100), random.randint(1, 100))

random.seed(B)
print(random.randint(1, 100))
print(random.randint(1, 100))