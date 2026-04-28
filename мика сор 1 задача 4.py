def reverse_string(text):
   
    return text[::-1]

user_input = input("Введите строку: ")
result = reverse_string(user_input)

print(f"Перевернутая строка: {result}")
