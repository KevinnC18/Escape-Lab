# =============================
# ETAPA 1
# SALIDA POR CONSOLA
# =============================
print("=" * 50)
print("            MISION PYTHON: ESCAPE LAB")
print("= " * 50) 
print()

print("Has despertado dentro de un laboratorio secreto.")
print("No recuerdas cómo llegaste hasta allí.")
print("Las luces parpadean lentamente")
print("Todas las puertas están bloqueadas. \n")


# ============================================
# ETAPA 2
# VARIABLES: RECORDAR INFORMACIÓN
# ============================================

nombre = input("Antes de comenzar, ¿cuál es tu nombre? \n")
print(f"Bienvenido(a), {nombre}")
print("Tu misión será encontrar la salida del laboratorio. \n")

# ============================================
# ETAPA 3
# TIPOS DE DATOS
# ============================================
print("Selecciona la dificultad:")

print("1. Fácil")
print("2. Normal")
print("3. Difícil")
dificultad = int(input("Opción: \n"))

# ============================================
# ETAPA 4
# TOMA DE DECISIONES: CONDICIONALES
# ============================================
if dificultad == 1:
    print("Has elegido la dificultad Fácil.")
    print("Recibirás pistas durante el juego.")
elif dificultad == 2:
    print("Has ecogido la dificultad Normal.")
elif dificultad == 3:
    print("Has ecogido la dificultad Difícil.")
    print("No reciiras ayuda durante el juego.")
else:
    print("La opción no existe. Se usará la dificultad normal.")
    dificultad = 2

# ============================================
# ETAPA 5
# VARIABLES BOOLEANAS
# ============================================
juego_activo = True
llave = False
tarjeta = False
codigo_descubierto = False

print("El laboratorio está listo... \n")

# ============================================
# ETAPA 6
# ALMACENAR DIVERSOS VALORES EN UN MISMO ESPACIO
# LISTAS
# ============================================
inventario = []
print("Tu inventario está vacio.")
print(inventario)
print()

# ============================================
# ETAPA 7
# DARLE LA CAPACIDAD AL VIDEOJUEGO DE REINCIAR Y NO TERMINE HASTA DECIDIRLO
# CICLOS: while Y for
# ============================================
while juego_activo == True:
    print("=" * 40)
    print("LABORATORIO - Recepción")
    print("=" * 40)

    print("1. Explorar recepción.")
    print("2. Revisar inventario.")
    print("3. Intentar abrir la puerta de salida.")
    print("4. Salir de juego. \n")

    opcion = input("Selecciona una opción: ")
    if opcion == "1":
        print("Exploras cuidadosamente la recepción")

        if not llave:
            print("Encuentras una pequeña llave.")
            print("La guardas en tu inventario.")
            llave = True
            inventario.append("Llave")
        elif not tarjeta:
            print("Después de seguir buscando, encuentras una tarjeta mágnetica.")
            print("La guardas en tu inventario.")
            tarjeta = True
            inventario.append("Tarjeta mágnetica")
        elif not codigo_descubierto:
            print("Encuentras una nota que dice: ")
            print("Código de emergencia: 314 \n")
            print("La guardas en tu inventario.")
            codigo_descubierto = True
            inventario.append("Código de emergencia (314)")
        else: 
            print("No encuentras nada más... \n")

    elif opcion == "2":
        print("==== INVENTARIO ====")
        if len(inventario) == 0:
            print("No tienes objetos actualmente en el inventario. \n")
        else: 
            for objeto in inventario:
                print("-", objeto)
                print()

    elif opcion == "3":
        print("Te acercas a la puerta principal.")

        if llave == True and tarjeta == True and codigo_descubierto == True:
            codigo = input("Ïntroduce el código: ")
            if codigo == "314":
                print("La puerta empezó a abrirse.")
                print("¡Has escapado del laboratorio! \n¡¡Felicitaciones!!")
                juego_activo = False
            else:
                print("Código incorrecto.")
        else:
            print("La puerta necesita un código para abrirse.")
            print("Puede que lo encuentres si exploras la recepción. \n")

    elif opcion == "4":
        print("No has logrado escapar, te resignas a esperar tu final... \n")
        juego_activo = False
    
    else:
        print("Opción invalida.")
    
print("=" * 50)
print("Gracias por jugar ESCAPE LAB - Python")
print("=" * 50)