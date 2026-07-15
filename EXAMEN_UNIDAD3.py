def calcular_costo_prestamo(dias):
    """
    Calcula el costo total del préstamo.
    Día 1: $50
    Día 2: $100 (duplica el anterior)
    Día 3: $200, etc.
    """
    if dias <= 0:
        return 0
    
    total = 0
    costo_dia_actual = 50
    for dia in range(1, dias + 1):
        total += costo_dia_actual
        costo_dia_actual *= 2 
        
    return total


def mostrar_menu():
    print("\n--- SISTEMA DE GESTIÓN - FERRETERÍA ---")
    print("1. Registrar devolución y calcular cobro")
    print("2. Mostrar historial de préstamos del día")
    print("3. Buscar herramienta en el historial")
    print("4. Cerrar sistema (Salir)")
    print("---------------------------------------")


historial_prestamos = []

while True:
    mostrar_menu()
    opcion = input("Seleccione una opción (1-4): ").strip()
    
    if opcion == "1":
        print("\n--- REGISTRAR DEVOLUCIÓN ---")
        cliente = input("Nombre del cliente: ").strip()
        herramienta = input("Herramienta prestada: ").strip()
        
        try:
            dias = int(input("¿Cuántos días tuvo la herramienta?: "))
            if dias <= 0:
                print(" Los días deben ser mayores a cero.")
                continue
        except ValueError:
            print(" Entrada inválida. Por favor, introduce un número entero.")
            continue


        costo_total = calcular_costo_prestamo(dias)
        
        prestamo = {
            "cliente": cliente,
            "herramienta": herramienta,
            "dias": dias,
            "total": costo_total
        }
        historial_prestamos.append(prestamo)
        
        print("\n==================================")
        print(f" Cobro para {cliente}:")
        print(f" Herramienta: {herramienta}")
        print(f" Días de préstamo: {dias}")
        print(f" TOTAL A PAGAR: ${costo_total} pesos")
        print("==================================")
        
    elif opcion == "2":
        print("\n--- HISTORIAL DE PRÉSTAMOS DEL DÍA ---")
        if not historial_prestamos:
            print("No se han registrado préstamos el día de hoy.")
        else:
            print(f"{'Cliente':<20} | {'Herramienta':<20} | {'Días':<6} | {'Total Cobrado':<12}")
            print("-" * 65)
            for registro in historial_prestamos:
                print(f"{registro['cliente']:<20} | {registro['herramienta']:<20} | {registro['dias']:<6} | ${registro['total']:<11}")
                
    elif opcion == "3":
        print("\n--- BUSCAR HERRAMIENTA ---")
        if not historial_prestamos:
            print("El historial está vacío. No hay herramientas que buscar.")
            continue
            
        busqueda = input("Ingrese el nombre de la herramienta a buscar: ").strip().lower()
        encontrados = []
        
        for registro in historial_prestamos:
            if busqueda in registro['herramienta'].lower():
                encontrados.append(registro)
                
        if encontrados:
            print(f"\nSe encontraron {len(encontrados)} registro(s) para '{busqueda}':")
            print(f"{'Cliente':<20} | {'Herramienta':<20} | {'Días':<6} | {'Total':<12}")
            print("-" * 65)
            for registro in encontrados:
                print(f"{registro['cliente']:<20} | {registro['herramienta']:<20} | {registro['dias']:<6} | ${registro['total']:<11}")
        else:
            print(f" No se encontraron registros de préstamos para la herramienta '{busqueda}' hoy.")
            
    elif opcion == "4":
        print("\nCerrando el sistema... ¡Buen día!")
        break
        
    else:
        print(" Opción no válida. Por favor, selecciona una opción del 1 al 4.")