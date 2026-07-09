def validar_nombre():
    """Valida que el nombre no esté vacío ni contenga solo espacios."""
    while True:
        nombre = input("Ingrese el nombre del socio: ")
        if nombre.strip():
            return nombre.strip()
        print("Error: El nombre no puede estar vacío ni contener solo espacios.")

def validar_clases():
    """Valida que las clases sean un número entero mayor o igual a cero."""
    while True:
        try:
            clases = int(input("Ingrese cantidad de clases disponibles: "))
            if clases >= 0:
                return clases
            print("Error: La cantidad de clases debe ser un número entero mayor o igual a cero.")
        except ValueError:
            print("Error: Debe ingresar un número entero válido.")

def validar_mensualidad():
    """Valida que la mensualidad sea un número decimal mayor que cero."""
    while True:
        try:
            mensualidad = float(input("Ingrese monto de la mensualidad: "))
            if mensualidad > 0:
                return mensualidad
            print("Error: La mensualidad debe ser un monto mayor a cero.")
        except ValueError:
            print("Error: Debe ingresar un número válido.")

def mostrar_menu():
    """Solo se encarga de mostrar las opciones del menú."""
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar socio")
    print("2. Buscar socio")
    print("3. Eliminar socio")
    print("4. Actualizar estado de socios")
    print("5. Mostrar socios")
    print("6. Salir")
    print("====================================")

def leer_opcion():
    """Solo se encarga de leer, validar y retornar una opción válida."""
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            print("Error: Opción inválida. Ingrese un número del 1 al 6.")
        except ValueError:
            print("Error: Debe ingresar un número entero.")

def agregar_socio(lista_socios):
    """Pide datos, usa validadores y agrega el diccionario a la lista."""
    print("\n--- Agregando nuevo socio ---")
    nombre = validar_nombre()
    clases = validar_clases()
    mensualidad = validar_mensualidad()
    
    nuevo_socio = {
        "nombre": nombre,
        "clases_disponibles": clases,
        "mensualidad": mensualidad,
        "activo": False
    }
    
    lista_socios.append(nuevo_socio)
    print("Socio agregado exitosamente.")

def buscar_socio(lista_socios, nombre):
    """Recibe la lista y el nombre. Retorna la posición o -1 si no existe."""
    for i in range(len(lista_socios)):

        if lista_socios[i]["nombre"].lower() == nombre.lower():
            return i
    return -1

def eliminar_socio(lista_socios):
    """Pide el nombre, busca al socio y lo elimina si lo encuentra."""
    print("\n--- Eliminar socio ---")
    nombre_a_eliminar = input("Ingrese el nombre del socio a eliminar: ")
    
    posicion = buscar_socio(lista_socios, nombre_a_eliminar)
    
    if posicion != -1:
        lista_socios.pop(posicion)
        print("Socio eliminado correctamente.")
    else:
        print(f"El socio '{nombre_a_eliminar}' no se encuentra registrado.")

def actualizar_estado(lista_socios):
    """Recorre la lista actualizando el estado 'activo' en base a las clases."""
    for socio in lista_socios:
        if socio["clases_disponibles"] > 0:
            socio["activo"] = True
        else:
            socio["activo"] = False

def mostrar_socios(lista_socios):
    """Actualiza estados y muestra a todos los socios con el formato exacto."""
    if not lista_socios:
        print("\nNo hay socios registrados en el sistema.")
        return

    actualizar_estado(lista_socios)
    
    print("\n=== LISTA DE SOCIOS ===")
    for socio in lista_socios:
        print(f"Nombre: {socio['nombre']}")
        print(f"Clases disponibles: {socio['clases_disponibles']}")
        print(f"Mensualidad: {socio['mensualidad']:.1f}")
        
        estado_texto = "ACTIVO" if socio["activo"] else "INACTIVO"
        print(f"Estado: {estado_texto}")
        print("************************************")

def main():
    socios = []
    
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        
        if opcion == 1:
            agregar_socio(socios)
            
        elif opcion == 2:
            print("\n--- Buscar socio ---")
            nombre_buscar = input("Ingrese el nombre a buscar: ")
            posicion = buscar_socio(socios, nombre_buscar)
            
            if posicion != -1:
                print(f"El socio '{nombre_buscar}' se encuentra en la posición {posicion} de la lista.")
            else:
                print("El socio no existe en el registro.")
                
        elif opcion == 3:
            eliminar_socio(socios)
            
        elif opcion == 4:
            actualizar_estado(socios)
            print("\nEl estado de los socios ha sido actualizado correctamente.")
            
        elif opcion == 5:
            mostrar_socios(socios)
            
        elif opcion == 6:
            print("\nGracias por preferirnos. ¡Nos vemos pronto!")
            break

if __name__ == "__main__":
    main()