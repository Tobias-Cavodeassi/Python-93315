###     FUNCIONES     ###

# Ejercicio

CONTACTOS = {}

def pedir_info():
    nombre = input("Ingrese el nombre del contacto: ")
    telefono = input("Ingrese el número de teléfono: ")
    email = input("Ingrese el correo electrónico: ")
    return nombre, telefono, email

def guardar_info(nombre, telefono, email):
    if telefono in CONTACTOS:
        print("El contacto ya está registrado.")
        return None
    elif telefono not in CONTACTOS:
        CONTACTOS[telefono] = {
            "nombre": nombre, 
            "email": email
            }
        
def buscar(nombre=None, telefono=None):
    if nombre is not None:
        for clave, valor in CONTACTOS.items():
            if valor["nombre"] == nombre:
                return CONTACTOS[clave]
    elif telefono is not None:
        return CONTACTOS[telefono]
    

nombre, telefono, email = pedir_info()
guardar_info(nombre, telefono, email)
print(buscar(nombre))
print(buscar(telefono=telefono))
print ("Contactos registrados:", CONTACTOS)