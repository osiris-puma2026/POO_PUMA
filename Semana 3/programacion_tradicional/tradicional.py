
# Registro de mascotas mediante programacion tradicional

# Funcion para solicitar los datos de una mascota
def ingresar_datos(numero):
    print("\nREGISTRO DE LA MASCOTA", numero)

    nombre = input("Nombre: ")
    tipo = input("Tipo de mascota: ")
    edad = int(input("Edad: "))

    return nombre, tipo, edad


# Funcion para presentar los datos ingresados
def presentar_datos(nombre, tipo, edad):
    print("\nInformacion registrada")
    print("Nombre:", nombre)
    print("Tipo:", tipo)
    print("Edad:", edad, "años")


# Registro de dos mascotas
mascota_a = ingresar_datos(1)
mascota_b = ingresar_datos(2)

# Presentacion de los registros
print("\n===== LISTA DE MASCOTAS =====")

presentar_datos(mascota_a[0], mascota_a[1], mascota_a[2])
presentar_datos(mascota_b[0], mascota_b[1], mascota_b[2])
