import calculadora
# from calculadora import sumar, restar

print(calculadora.sumar(2,2))  # Output: 4
print(calculadora.restar(2,2))  # Output: 0

# En este caso la funcion sumar y restar estan en otro archivo llamado calculadora.py, y se importan en este archivo main.py para poder utilizarlas. "calculadora.py" se utiliza como MODULO, y se importa en el archivo main.py para poder utilizar las funciones sumar y restar. 
# De esta manera se puede organizar mejor el codigo y reutilizar funciones en diferentes archivos. Si hay un error en algun archivo, se puede corregir en ese archivo y no en todos los archivos donde se utiliza la funcion.

# Puedo usar "import calculadora" para importar todas las funciones del archivo calculadora.py, o puedo usar "from calculadora import sumar, restar" para importar solo las funciones sumar y restar.

# Tambien se puede asignar un alias a un modulo, por ejemplo "import calculadora as calc", y luego utilizar "calc.sumar(2,2)" para llamar a la funcion sumar. Esto es util cuando se tienen modulos con nombres largos o cuando se quiere evitar conflictos de nombres con otros modulos.