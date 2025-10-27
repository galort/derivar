import sympy as sp                                               # Importamos sympy para trabajar con matematicas simbolica

def mostrar_menu():
    """Muestra un menu simple con las opciones disponibles"""
    print("\n" + "="*35)
    print("   CALCULADORA DE DERIVADAS")
    print("="*35)
    print("1. Derivadas por definicion")
    print("2. Derivadas por tablas")
    print("3. Salir")
    print("="*35)

def derivada_por_definicion():
    """Calcula la derivada usando la definicion formal con limites"""
    print("\n--- DERIVADAS POR DEFINICION ---")
    print("(Metodo academico usando limites)")
    
    # Definimos los simbolos que vamos a usar
    x = sp.Symbol('x')                                          # 'x' sera nuestra variable
    h = sp.Symbol('h')                                          # 'h' sera el incremento
    
    # Pedimos la funcion al usuario
    funcion_s = input("Ingresa f(x): ")
    
    # Convertimos el texto a expresion matematica
    funcion = sp.sympify(funcion_s)
    
    # Aplicamos la formula de la definicion: [f(x+h) - f(x)] / h
    cociente = (funcion.subs(x, x + h) - funcion) / h
    
    # Calculamos el limite cuando h tiende a 0
    derivada = sp.limit(cociente, h, 0)

    # Mostramos resultados
    print(f"\nFuncion original: f(x) = {funcion}")
    print(f"Derivada calculada: f'(x) = {derivada}")

def derivada_directa():
    """Calcula la derivada directamente usando las reglas del calculo"""
    print("\n--- DERIVADA POR TABLAS ---")
    print("(Funciona con polinomios, trigonometricas, exponenciales, logaritmicas, etc.)")
    
    # Definimos la variable
    x = sp.Symbol('x')
    
    # Pedimos la funcion
    funcion_s = input("Ingresa la funcion: ")
    funcion = sp.sympify(funcion_s)
    
    # Calculamos la derivada automaticamente
    derivada = sp.diff(funcion, x)
    
    # Mostramos resultados
    print(f"\nFuncion: f(x) = {funcion}")
    print(f"Derivada: f'(x) = {derivada}")

def menu():
    """Funcion principal que controla el programa"""
    while True:
        mostrar_menu()
        
        opcion = input("Elige una opcion (1-3): ")
        
        try:
            if opcion == "1":
                derivada_por_definicion()
            elif opcion == "2":
                derivada_directa()
            elif opcion == "3":
                print("¡Adios!")
                break
            else:
                print("Opción invalida.")
        
        except Exception as e:
            print(f"Error: {e}")
            print("Verifica que la funcion este escrita correctamente.")
        
        input("\nPresiona Enter para continuar...")
# Punto de entrada del programa
if __name__ == "__main__":
    menu()