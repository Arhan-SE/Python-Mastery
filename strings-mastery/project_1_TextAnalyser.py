user_input = input(": ")
text = user_input.replace(" ", "")

print(f"Total Characters: {len(user_input) - len(str(user_input.find(' ')))}")
print(f"Total Words: {len(user_input.split())}")
print(f"Total UpperCase: {sum(1 for char in user_input if char.isupper())}")
print(f"Total LowerCase: {sum(1 for char in user_input if char.islower())}")
print(f"Total Digits: {sum(1 for char in user_input if char.isnumeric())}")
print(f"Most frequest Characters: {max(text, key=text.count)}")
