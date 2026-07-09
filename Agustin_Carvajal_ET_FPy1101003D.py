juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}

print("========== MENU PRINCIPAL ==========")
print("1. Stock por plataforma")
print("2. Búsqueda de juegos por rango de precio")
print("3. Actualizar precio de juego")
print("4. Agregar juego")
print("5. Eliminar juego")
print("6. Salir")
print("====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Por Favor ingrese la opcion que desea."))
            if opcion > 6 or opcion < 0:
                print("debe ingresar un numero entero valido")
            else:
                return ValueError
           
        except ValueError:
            print("debe ingresar un numero entero valido")
            return

def stock_plataforma(plataforma):
    stock_total_plataforma = 0
    for clave in juegos:
        if juegos[clave][1].lower()==plataforma.lower():
            stock_total_plataforma = stock_total_plataforma + inventario[clave][1]
            for clave in inventario:
                print(f"se han encontrado {stock_total_plataforma} juegos de {plataforma}")

plataforma = input("ingrese la plataforma que desee: ")

def busqueda_precio(p_min, p_max):

def val_plataforma (plataforma):
def val_multiplayer (multiplayer):
def val_stock (stock):
def val_precio (precio):
def val_clasificacion (clasifiacion):


def programa_principal():
    while True:
        