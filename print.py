# This article is about the print function in Python. The print function is used to output data to the console or terminal. It can take multiple arguments and can be formatted in various ways. The print function is a built-in function in Python and is commonly used for debugging and displaying information to the user.
print("*** Para imprimir en Python, se utiliza la función print(). Esta función puede tomar uno o más argumentos y los imprimirá en la consola. *** \n")
print("Por ejemplo, para imprimir un mensaje simple, puedes usar: \"\" o \'\' para delimitar la cadena de texto. \n")
print("¡Hola, mundo! \n")

print('Imprimir nueva linea \\n \n')  # This will print a newline character.
print('\t Imprimir espaciado de un TAB \\t \n')  # This will print a tab character.

# The print function can take multiple arguments and will separate them with a space by default.
print("Hello", "world", "from", "Python")   

# The print function can also be formatted using f-strings or the format method.
name = "Alice"  
age = 30
print(f"My name is {name} and I am {age} years old. \nThis is an f-string.")  # Using f-string for formatting.
print("My name is {} and I am {} years old. \nThis is using the format method.".format(name, age))  # Using the format method for formatting.

# The print function can also be used to print to a file instead of the console by using the file parameter.
with open("output.txt", "w") as file:
    print("This will be written to the file.", file=file)

# The print function can also be used to print to the standard error stream by using the file parameter with sys.stderr.
import sys
print("This is an error message.", file=sys.stderr)

# The print function can also be used to control the end character and the separator between arguments.
print("Hello", "world", sep="-", end="!\n")  # Output: Hello-world!

# The print function can also be used to print a list or other iterable by unpacking it with the * operator.
my_list = [1, 2, 3, 4, 5]
print(*my_list)  # Output: 1 2 3 4 5

# This will prompt the user for input and print it.
#print(input("Enter something: ")) 
