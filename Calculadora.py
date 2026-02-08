print(f'*** Calculadora con Funciones ***')

def Menu():
    print(f''' Operaciones disponibles:
    1. Suma
    2. Resta
    3. Multiplicación
    4. División
    5. Salir''')
    return int(input('Seleccione una opción: '))

def pedir_valores():
    operador1 = float(input('Ingrese el 1: '))
    operador2 = float(input('Ingrese el 2: '))
    return operador1, operador2

def ejecutar_operacion(opcion, salir):
    #Solicitar los valores de los operadores
    operador1, operador2 = 0, 0
    if 1 <= opcion <= 4:
        operador1, operador2 = pedir_valores()
    resultado = 0
    if opcion == 1:
        resultado = operador1 + operador2
        print(f'El resultado de la suma es: {resultado}')
    elif opcion == 2:
        resultado = operador1 - operador2
        print(f'El resultado de la resta es: {resultado}')      
    elif opcion == 3:
        resultado = operador1 * operador2
        print(f'El resultado de la multiplicación es: {resultado}')
    elif opcion == 4:        
            resultado = operador1 / operador2
            print(f'El resultado de la división es: {resultado}')
    elif opcion == 5:
        print(f'Gracias por usar la calculadora')
        salir = True
    else:
        print(f'La opción seleccionada no es válida')
    return salir
    
    

#Programa Principal
if __name__ == '__main__':
    salir = False
    while not salir:
        opcion = Menu()
        salir = ejecutar_operacion(opcion, salir)
        