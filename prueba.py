
    import random
def saludar():
    print("hola carnal")
saludar()


def cargar_empleados():
    codigos = []
    salarios_hora = []
    horas_trabajadas = []

    for i in range(10):
        codigos.append(random.randint(100, 199))
        salarios_hora.append(random.randint(3, 5))
        horas_trabajadas.append(random.randint(30, 50))
        
    return codigos, salarios_hora, horas_trabajadas

def buscar_indice(codigos, codigo_buscar):
    i = 0
    while i < len(codigos):
        if codigos[i] == codigo_buscar:
            return i
        i += 1
    return -1

def salario_bruto(salarios_hora, horas_trabajadas, indice):
    sb = salarios_hora[indice] * horas_trabajadas[indice]
    return sb

# Programa principal
codigos, salarios_hora, horas_trabajadas = cargar_empleados()

print(codigos,"codigo de trabajador")
print(salarios_hora,"horas")
print(horas_trabajadas,"HTrabajadas")

n = int(input("Cuántos empleados consultar? "))

contador = 0
while contador < n:
    codigo_buscar = int(input("Ingrese código del empleado: "))
    i = buscar_indice(codigos, codigo_buscar)
    if i != -1:
        sb = salario_bruto(salarios_hora, horas_trabajadas, i)
        print("Empleado", codigo_buscar)
        print("Salario por hora:", salarios_hora[i])
        print("Horas trabajadas:", horas_trabajadas[i])
        print("Salario bruto:", sb)
    else:
        print("Empleado no encontrado")
    
    contador += 1
