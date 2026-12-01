num1 = int(input("Digite o primeiro número:\n "))
num2 = int(input("Digite o segundo número:\n "))

# Aritmética
sum = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2
modulus = num1 % num2
# Exponenciação 
exponentiation = num1 ** num2

print(f"Potência do número {num1} por {num2} é: {exponentiation}")
print(f"Resto da divisão de {num1} por {num2} é: {modulus}")

# Comparação
is_equal = num1 == num2
is_different = num1 != num2
is_greater = num1 > num2
is_less = num1 < num2
is_greater_equal = num1 >= num2
is_less_equal = num1 <= num2
is_smaller = num1 < num2

print(f"Os números {num1} e {num2} são iguais? {is_equal}")
print(f"Os números {num1} e {num2} são diferentes? {is_different}")
print(f"O número {num1} é maior que {num2}? {is_greater}")
print(f"O número {num1} é menor que {num2}? {is_less}")
print(f"O número {num1} é maior ou igual a {num2}? {is_greater_equal}")
print(f"O número {num1} é menor ou igual a {num2}? {is_less_equal}")
print(f"O número {num1} é menor que {num2}? {is_smaller}")

# Atribuição
num1 += num2
print(f"O número {num1} é maior que {num2}? {is_greater}")