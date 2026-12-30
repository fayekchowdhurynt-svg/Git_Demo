import random

# 1. Random integer between 1 and 10 (inclusive)
num = random.randint(1, 10)
print(f"Random integer: {num}")

# 2. Random float between 0.0 and 1.0
decimal = random.random()
print(f"Random float: {decimal:.4f}")

# 3. Pick one random item from a list
colors = ["red", "blue", "green", "yellow"]
chosen = random.choice(colors)
print(f"Random choice: {chosen}")

# 4. Shuffle a list in place
deck = [1, 2, 3, 4, 5]
random.shuffle(deck)
print(f"Shuffled list: {deck}")

# 5. Pick multiple unique items without replacement
sample = random.sample(colors, k=2)
print(f"Random sample of 2: {sample}")
