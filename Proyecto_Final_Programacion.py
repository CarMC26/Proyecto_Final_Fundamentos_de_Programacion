import os

def menu_opciones(opcion):
    #Funciona como barra de opciones
    print("Menú General")
    print("")
    menu = [
        '1. Ubicación', 
        '2. Uso de aplicaciones',
        "3. Profesores",
        "4. Becas",
        "5. Intercambios",
        "6. Semana Tec",
        "7. Asesoramiento",
        "8. Otros",
        "9. Ninguna"
    ]
    for op in menu:
        print(op)
    print("")
    opcion = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))
    print("")
    return opcion

def preguntas(opcion):
    #Sirve para guardar todas las preguntas en una sola matriz 

    preguntas = [
        [
            "¿No encuentras tu salón?",
            "¿No sabes dónde está un edificio?",
            "¿No sabes cómo llegar a algún lugar?",
            "¿No sabes dónde está algo dentro del campus?",
            "Otros",
            "Regresar a menú general"
        ],
        [
            "¿Tienes dudas sobre mi Tec?",
            "¿Tienes dudas sobre Canvas?",
            "¿Tienes dudas sobre Outlook?",
            "¿Tienes dudas sobre Tec trasporte?",
            "¿Tienes dudas sobre mi Tec celular?",
            "Otros",
            "Regresar a menú general"
        ],
        [
            "¿No sabes donde puedes ver la información para contactar a tu profesor?",
            "¿No sabes que profesor te toco?",
            "¿No sabes cómo hablar con tu profesor?",
            "Otros",
            "Regresar a menú general"
        ],
        [
            "¿Qué tipos de beca existen?",
            "¿Cuáles son los requisitos para obtener una?",
            "¿Cómo y cuándo se solicita la beca?",
            "¿No sabes qué documentos debes entregar?",
            "¿No sabes cómo funciona la asignacion de área/proyecto de Servicio Becario?",
            "¿No sabes si puedes cambiar de horario o de área?",
            "Otros",
            "Regresar a menú general"
        ],
        [
            "¿No sabes qué programas internacionales existen y cuál te conviene?",
            "¿No sabes cuáles son los requisitos para participar (promedio, créditos, idioma)?",
            "¿No sabes cómo y cuándo postularte (convocatorias y fechas límite)?",
            "¿No sabes qué documentos suelen pedir para tu solicitud?",
            "¿No sabes cómo se revalidan materias o se acreditan los créditos?",
            "¿No sabes si puedes usar tu beca y/o financiamiento durante el programa?",
            "Otros",
            "Regresar a menú general"
        ],
        [
            "¿No sabes qué es Semana Tec?",
            "¿No sabes cuándo te toca Semana Tec?",
            "¿No sabes qué pasa si el cupo se llena?",
            "¿No sabes si puedes cambiarte de Semana Tec?",
            "¿No sabes cómo se evalúa?",
            "¿No sabes qué pasa si faltas o no entregas un trabajo?",
            "Otros",
            "Regresar a menú general"
        ],
        [
            "¿No sabes con quién asesorarte sobre tu carrera?",
            "¿No sabes dónde ver las asesorías de profesores?",
            "¿No sabes a qué asesorías externas puedes acudir?",
            "¿No sabes dónde buscar oportunidades?",
            "¿No sabes qué hacer si necesitas orientación?",
            "Otros",
            "Regresar a menú general"
        ]
    ]
    if opcion is None:
        return preguntas
    
    categoria = preguntas[opcion - 1]
    for i, item in enumerate(categoria, start=1):
        print(f"{i:2d}. {item}")

def guardar_en_historial(ruta_historial, opcion_elegida, registro):
    pregunta = registro[2]
    respuesta = registro[3]

    with open(ruta_historial, "a") as archivo:
        archivo.write(f"Opción: {opcion_elegida}\n")
        archivo.write(f"Pregunta: {pregunta}\n")
        archivo.write(f"Respuesta: {respuesta}\n\n")

    id_pregunta = registro[0]
    carpeta = os.path.dirname(ruta_historial)
    ruta_general = os.path.join(carpeta, "historial_general.txt")
    historial_general = []

    if os.path.isfile(ruta_general):
        with open(ruta_general, "r") as archivo:
            for linea in archivo:
                linea = linea.strip()

                if linea != "":
                    datos = linea.split("|")
                    consultas = int(datos[2])
                    historial_general.append([datos[0], datos[1], consultas])

    encontrada = False

    for fila in historial_general:
        if fila[0] == id_pregunta:
            fila[1] = pregunta
            fila[2] = fila[2] + 1
            encontrada = True
            break

    if not encontrada:
        historial_general.append([id_pregunta, pregunta, 1])

    total = 0

    for fila in historial_general:
        total = total + fila[2]

    historial_general.sort(key=lambda fila: fila[2], reverse=True)

    with open(ruta_general, "w") as archivo:
        for fila in historial_general:
            porcentaje = fila[2] / total * 100
            archivo.write(f"{fila[0]}|{fila[1]}|{fila[2]}|{porcentaje:.2f}%\n")


def buscar_preguntas(texto, respuestas):
    palabras = texto.lower().split()
    resultados = []

    for registro in respuestas:
        pregunta = registro[2].lower()

        for palabra in palabras:
            if palabra in pregunta:
                resultados.append(registro)
                break

    return resultados

def otra_pregunta():
    respuesta = input("\n¿Tienes otra pregunta? (s/n): ").strip().lower()

    while respuesta != "s" and respuesta != "n":
        respuesta = input("Escribe s o n: ").strip().lower()

    if respuesta == "s":
        return menu_opciones(0)

    else: return 9

def elegir_respuesta(resultados):
    for numero, registro in enumerate(resultados, start=1):
        print(f"{numero}. {registro[2]}")

    sirve = input("¿Alguna de estas preguntas te sirve? (s/n): ").strip().lower()

    if sirve == "n":
        return None

    seleccion = input("¿Qué número de pregunta quieres abrir? ").strip()

    while True:
        if seleccion.isdecimal():
            numero = int(seleccion)

            if 1 <= numero <= len(resultados):
                return resultados[numero - 1]



def main():
    carpeta_programa = os.path.dirname(os.path.abspath(__file__))
    nombre = input("Escribe tu nombre: ").strip()
    matricula = input("Escribe tu matrícula: ").strip().upper()

    ruta_historial = os.path.join(carpeta_programa, f"historial_{matricula}.txt")

    with open(ruta_historial, "a", encoding="utf-8") as archivo:
        if os.path.getsize(ruta_historial) == 0:
            archivo.write(f"Nombre: {nombre}\n")
            archivo.write(f"Matrícula: {matricula}\n\n")

    print()
    print()

    carpeta_programa = os.path.dirname(os.path.abspath(__file__))
    ruta = os.path.join(carpeta_programa, "preguntas_base.txt")
    respuestas = []
    with open(ruta, "r") as archivo:
        for linea in archivo.readlines():
            linea = linea.strip()
            if linea != "":
                registro = linea.split("|", 3)
                respuestas.append(registro)
    
    opcion = 0
    opcion = menu_opciones(opcion)
    while opcion < 9 and opcion >= 1:
        #Funciona como un almacenador de infromacion ademas de que permite preguntar mas de una ves 
        match opcion:
            case 1:
                #Funciona para resolver cada caso particularmente 
                print("Menú de ubicación")
                preguntas(opcion)
                opcion_ubicacion = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))

                if opcion_ubicacion <= 6:
                    #Funciona para no recibir valores erroneos
                    match opcion_ubicacion:
                        #Funciona para resolver cada caso de esta seccion particularmente 
                        case 1:
                            registro = respuestas[0]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Ubicación", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 2:
                            registro = respuestas[1]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Ubicación", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 3:
                            registro = respuestas[2]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Ubicación", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 4:
                            registro = respuestas[3]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Ubicación", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 5:
                            print("")
                        case 6:
                            menu_opciones(opcion)
                else:
                    #funciona para dar una segunda oportunidad en caso de error 
                    print()
                    print("Seleccione una de las opciones")
                    print()
                    preguntas(opcion)
                    opcion_ubicacion = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))
               
                       

            case 2:
                print("Menú de aplicaciones")
                preguntas(opcion)
                opcion_applicacion = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))

                if opcion_applicacion <= 7:
                    match opcion_applicacion:
                        case 1:
                            registro = respuestas[4]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Aplicaciones", registro)
                            opcion = otra_pregunta()
                            print()
                        case 2:
                            registro = respuestas[5]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Aplicaciones", registro)
                            opcion = otra_pregunta()
                            print()
                        case 3:
                            registro = respuestas[6]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Aplicaciones", registro)
                            opcion = otra_pregunta()
                            print()
                        case 4:
                            registro = respuestas[7]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Aplicaciones", registro)
                            opcion = otra_pregunta()
                            print()
                        case 5:
                            registro = respuestas[8]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Aplicaciones", registro)
                            opcion = otra_pregunta()
                            print()
                        case 6:
                            print()
                        case 7:
                            menu_opciones(opcion)
                       
                else:
                    print()
                    print("Seleccione una de las opciones")
                    print()
                    print("Menú de aplicaciones")
                    preguntas(opcion)
                    opcion_applicacion = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))
                    

                    if 1 <= opcion_applicacion <= 5:
                        registro = respuestas[4 + opcion_applicacion - 1]
                        print(registro[3])
                        guardar_en_historial(ruta_historial, "Aplicaciones", registro)
                        opcion = otra_pregunta()
            case 3:
                print("Menú de profesores")
                print(preguntas(opcion))
                opcion_profesores = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))

                if opcion_profesores <= 5:
                    match opcion_profesores:
                        case 1:
                            registro = respuestas[9]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Profesores", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 2:
                            registro = respuestas[10]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Profesores", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 3:
                            registro = respuestas[11]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Profesores", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 4:
                            print("")
                        case 5:
                            menu_opciones(opcion)
                        
                else:
                    print()
                    print("Seleccione una de las opciones")
                    print()
                    print("Menú de profesores")
                    preguntas(opcion)
                    opcion_profesores = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))


                    if 1 <= opcion_profesores <= 3:
                        registro = respuestas[9 + opcion_profesores - 1]
                        print(registro[3])
                        guardar_en_historial(ruta_historial, "Profesores", registro)
                        opcion = otra_pregunta()
            case 4:
                print("Menú de becas")
                preguntas(opcion)
                opcion_becas = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))

                if opcion_becas <= 8:
                    match opcion_becas:
                        case 1:
                            registro = respuestas[12]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Becas", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 2:
                            registro = respuestas[13]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Becas", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 3:
                            registro = respuestas[14]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Becas", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 4:
                            registro = respuestas[15]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Becas", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 5:
                            registro = respuestas[16]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Becas", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 6:
                            registro = respuestas[17]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Becas", registro)
                            opcion = otra_pregunta()
                            print()
                        case 7:
                            print()
                        case 8:
                            menu_opciones(opcion)
                        
                else:
                    print(" ")
                    print("Seleccione una de las opciones")
                    print()
                    print("Menú de becas")
                    preguntas(opcion)
                    opcion_becas = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))

                
                

                    if 1 <= opcion_becas <= 6:
                        registro = respuestas[12 + opcion_becas - 1]
                        print(registro[3])
                        guardar_en_historial(ruta_historial, "Becas", registro)
                        opcion = otra_pregunta()
            case 5:
                print("Menú de intercambios")
                preguntas(opcion)
                opcion_Interacional = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))

                if opcion_Interacional <= 8:
                    match opcion_Interacional:
                        case 1:
                            registro = respuestas[18]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Intercambios", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 2:
                            registro = respuestas[19]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Intercambios", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 3:
                            registro = respuestas[20]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Intercambios", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 4:
                            registro = respuestas[21]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Intercambios", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 5:
                            registro = respuestas[22]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Intercambios", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 6:
                            registro = respuestas[23]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Intercambios", registro)
                            opcion = otra_pregunta()
                            print()
                        case 7:
                            print()
                        case 8:
                            menu_opciones(opcion)
                        
                else:
                    print()
                    print("Seleccione una de las opciones")
                    print()
                    print("Menú de intercambios")
                    preguntas(opcion)
                    opcion_Interacional = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))
                

                    if 1 <= opcion_Interacional <= 6:
                        registro = respuestas[18 + opcion_Interacional - 1]
                        print(registro[3])
                        guardar_en_historial(ruta_historial, "Intercambios", registro)
                        opcion = otra_pregunta()
            case 6:
                print("Menú Semana Tec")
                preguntas(opcion)
                opcion_Semana_Tec = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))

                if opcion_Semana_Tec <= 8:
                    match opcion_Semana_Tec:
                        case 1:
                            registro = respuestas[24]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Semana Tec", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 2:
                            registro = respuestas[25]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Semana Tec", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 3:
                            registro = respuestas[26]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Semana Tec", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 4:
                            registro = respuestas[27]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Semana Tec", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 5:
                            registro = respuestas[28]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Semana Tec", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 6:
                            registro = respuestas[29]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Semana Tec", registro)
                            opcion = otra_pregunta()
                            print()
                        case 7:
                            print()
                        case 8:
                            menu_opciones(opcion)
                        
                else:
                    print()
                    print("Seleccione una de las opciones")
                    print()
                    print("Menú Semana Tec")
                    preguntas(opcion)
                    opcion_Semana_Tec = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))

                    


                    if 1 <= opcion_Semana_Tec <= 6:
                        registro = respuestas[24 + opcion_Semana_Tec - 1]
                        print(registro[3])
                        guardar_en_historial(ruta_historial, "Semana Tec", registro)
                        opcion = otra_pregunta()
            case 7:
                print("Menú Asesoramiento")
                preguntas(opcion)
                opcion_Asesoramiento = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))

                if opcion_Asesoramiento <= 7:
                    match opcion_Asesoramiento:
                        case 1:
                            registro = respuestas[30]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Asesoramiento", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 2:
                            registro = respuestas[31]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Asesoramiento", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 3:
                            registro = respuestas[32]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Asesoramiento", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 4:
                            registro = respuestas[33]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Asesoramiento", registro)
                            opcion = otra_pregunta()
                            print("")
                        case 5:
                            registro = respuestas[34]
                            print(registro[3])
                            guardar_en_historial(ruta_historial, "Asesoramiento", registro)
                            opcion = otra_pregunta()
                            print()
                        case 6:
                            print()
                        case 7:
                            menu_opciones(opcion)
                        
                else:
                    print()
                    print("Seleccione una de las opciones")
                    print()
                    print("Menú Asesoramiento")
                    preguntas(opcion)
                    opcion_Asesoramiento = int(input("Selecciona el número que corresponda a la sección de tu pregunta: "))


                    if 1 <= opcion_Asesoramiento <= 5:
                        registro = respuestas[30 + opcion_Asesoramiento - 1]
                        print(registro[3])
                        guardar_en_historial(ruta_historial, "Asesoramiento", registro)
                        opcion = otra_pregunta()
            case 8:
                mensaje = "¿Qué estás buscando?: "

                while True:
                    busqueda = input(mensaje).strip()


                    mensaje = "Prueba con otras palabras: "
                    resultados = buscar_preguntas(busqueda, respuestas)

                    if not resultados:
                        print("No encontré preguntas relacionadas.")
                        continue

                    print("Encontré estas preguntas relacionadas:")
                    registro = elegir_respuesta(resultados)

                    if registro is None:
                        continue

                    print("Respuesta:", registro[3])
                    guardar_en_historial(ruta_historial, "Otros", registro)
                    opcion = otra_pregunta()
                    break

                
                
                
    print()
    print("Espero haber resuelto tus dudas")
    print("Github: https://github.com/CarMC26/Proyecto_Final_Fundamentos_de_Programacion")

                
        
        
main()










