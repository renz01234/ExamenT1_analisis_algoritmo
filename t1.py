# -------------------------------
# Clase Puesto (registro)
# -------------------------------
class Puesto:
    def __init__(self, codigo, descripcion, area, plazas, sueldo):
        self.codigo = codigo
        self.descripcion = descripcion
        self.area = area
        self.plazas = plazas
        self.sueldo = sueldo

# Lista principal
lista_puestos = []

# -------------------------------
# VALIDACIONES
# -------------------------------
def validar_string(texto):
    return len(texto) >= 3

def validar_numero(n):
    return n > 0

# -------------------------------
# 1. AGREGAR (búsqueda lineal)
# -------------------------------
def agregaPuesto():
    try:
        codigo = int(input("Código: "))
        descripcion = input("Descripción: ")
        area = input("Área: ")
        plazas = int(input("Plazas: "))
        sueldo = float(input("Sueldo: "))

        if not validar_string(descripcion) or not validar_string(area):
            print("Error: texto mínimo 3 caracteres")
            return

        if not (validar_numero(codigo) and validar_numero(plazas) and validar_numero(sueldo)):
            print("Error: números deben ser > 0")
            return

        # Búsqueda lineal
        for p in lista_puestos:
            if p.codigo == codigo or p.descripcion == descripcion or p.area == area:
                print("Error: puesto duplicado")
                return

        lista_puestos.append(Puesto(codigo, descripcion, area, plazas, sueldo))
        print("Puesto agregado correctamente")

    except:
        print("Error en datos ingresados")

# -------------------------------
# 2. MOSTRAR
# -------------------------------
def mostrarTodo():
    if len(lista_puestos) == 0:
        print("No hay datos")
        return

    for p in lista_puestos:
        print(p.codigo, p.descripcion, p.area, p.plazas, p.sueldo)

# -------------------------------
# 3. BURBUJA + ELIMINAR
# -------------------------------
def burbuja_codigo_desc():
    n = len(lista_puestos)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista_puestos[j].codigo < lista_puestos[j + 1].codigo:
                lista_puestos[j], lista_puestos[j + 1] = lista_puestos[j + 1], lista_puestos[j]

def borraPuesto():
    if len(lista_puestos) == 0:
        print("Lista vacía")
        return

    codigo = int(input("Código a eliminar: "))

    burbuja_codigo_desc()

    for i in range(len(lista_puestos)):
        if lista_puestos[i].codigo == codigo:
            lista_puestos.pop(i)
            print("Puesto eliminado")
            return

    print("No encontrado")

# -------------------------------
# 4. INSERCIÓN + BINARIA
# -------------------------------
def insercion_sueldo_desc():
    for i in range(1, len(lista_puestos)):
        actual = lista_puestos[i]
        j = i - 1
        while j >= 0 and lista_puestos[j].sueldo < actual.sueldo:
            lista_puestos[j + 1] = lista_puestos[j]
            j -= 1
        lista_puestos[j + 1] = actual

def busqueda_binaria_sueldo(valor):
    inicio = 0
    fin = len(lista_puestos) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2

        if lista_puestos[medio].sueldo == valor:
            return medio
        elif lista_puestos[medio].sueldo < valor:
            fin = medio - 1
        else:
            inicio = medio + 1

    return -1

def buscaSueldo():
    if len(lista_puestos) == 0:
        print("Lista vacía")
        return

    sueldo = float(input("Sueldo a buscar: "))

    insercion_sueldo_desc()

    pos = busqueda_binaria_sueldo(sueldo)

    if pos == -1:
        print("No encontrado")
        return

    print("Resultados:")

    # Izquierda
    i = pos
    while i >= 0 and lista_puestos[i].sueldo == sueldo:
        print(lista_puestos[i].codigo, lista_puestos[i].descripcion)
        i -= 1

    # Derecha
    i = pos + 1
    while i < len(lista_puestos) and lista_puestos[i].sueldo == sueldo:
        print(lista_puestos[i].codigo, lista_puestos[i].descripcion)
        i += 1

# -------------------------------
# 5. SELECCIÓN + VORAZ (CORREGIDO)
# -------------------------------
def seleccion_total_desc():
    n = len(lista_puestos)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            total_j = lista_puestos[j].plazas * lista_puestos[j].sueldo
            total_max = lista_puestos[max_idx].plazas * lista_puestos[max_idx].sueldo

            if total_j > total_max:
                max_idx = j

        lista_puestos[i], lista_puestos[max_idx] = lista_puestos[max_idx], lista_puestos[i]

def puestosAContratar():
    if len(lista_puestos) == 0:
        print("Lista vacía")
        return

    presupuesto = float(input("Presupuesto total: "))

    seleccion_total_desc()

    total = 0
    encontrado = False

    for p in lista_puestos:
        costo = p.plazas * p.sueldo

        if total + costo <= presupuesto:
            print(p.codigo, p.descripcion, "Costo:", costo)
            total += costo
            encontrado = True
        else:
            continue  # 🔥 CORREGIDO

    if not encontrado:
        print("No alcanza para contratar ningún puesto")

# -------------------------------
# MENÚ PRINCIPAL
# -------------------------------
def menu():
    while True:
        print("\n1. Agregar")
        print("2. Mostrar")
        print("3. Borrar")
        print("4. Buscar sueldo")
        print("5. Puestos a contratar")
        print("6. Salir")

        op = input("Opción: ")

        if op == "1":
            agregaPuesto()
        elif op == "2":
            mostrarTodo()
        elif op == "3":
            borraPuesto()
        elif op == "4":
            buscaSueldo()
        elif op == "5":
            puestosAContratar()
        elif op == "6":
            print("Programa finalizado")
            break
        else:
            print("Opción inválida")

menu()