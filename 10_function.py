def my_function():
    print("esto es una funcion")

my_function()
my_function()

def sum_two_values(first_number,second_number):
    print(first_number + second_number)

sum_two_values(5,7)
sum_two_values(1.4, 5.2)
sum_two_values(1234, 128192)

sum_two_values("1","3")



#return

def sum_two_values_return(first_number,second_number):
    return first_number + second_number

sum_two_values_return(19, 5)
#no se muestra en la pantanlla


my_result = sum_two_values_return(10,5)
print(my_result)


#funcion con varios patametros y f-string

def print_name(name,surname):
    print(f"{name} {surname}")

print_name("Anqi", "Yang")

#argumentos com nombre

print_name(surname="Yang",name="Anqi")

#*paramrtros con valor por defecto *args

def print_name_with_default(name,surname,alias="sin alias"):
    print(f"{name} {surname} {alias}")

print_name_with_default("Anqi", "Yang")


#*texts  
def print_upper_texts(*texts):
    for text in texts:
        print(text.upper())#Mayusculo

print_upper_texts("Hola","Python","Porfegeralv")
print_upper_texts("Hola")