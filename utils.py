def write_code(prompt):
    prompt = prompt.lower()

    if "prime" in prompt:
        return '''Sure! Here's a simple Python program to check for prime numbers:

```python
num = int(input("Enter a number: "))
if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a prime number")
            break
    else:
        print(num, "is a prime number")
else:
    print(num, "is not a prime number")
```'''

    if "factorial" in prompt:
        return '''Sure! Here's a Python program to calculate factorial:

```python
num = int(input("Enter a number: "))
fact = 1
for i in range(1, num + 1):
    fact *= i
print("Factorial is", fact)
```'''

    return "I can write simple Python programs. Try asking me for a 'prime number checker' or 'factorial program'."
