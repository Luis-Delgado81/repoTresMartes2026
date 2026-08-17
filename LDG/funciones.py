#Funcion para registrar un grupo

def registrar_grupo(nombre_grupo, numero_integrantes):
    integrantes = []
    print(f"Grupo registrado: {nombre_grupo}")
    for _ in range(numero_integrantes):
        integrante = {
            "nombre": input(f"Ingrese el nombre del integrante del grupo {nombre_grupo}: "),
            "correo": input(f"Ingrese el correo del integrante del grupo {nombre_grupo}: "),
            "contraseña": input(f"Ingrese la contraseña del integrante del grupo {nombre_grupo}: ")
        }
        integrantes.append(integrante)
    return integrantes

#funcion para evaluar grupo

def evaluar_grupo(integrantes, notas_eficiencia, notas_estabilidad, notas_modelo):

    promedio_eficiencia = sum(notas_eficiencia) / len(notas_eficiencia)

    promedio_estabilidad = sum(notas_estabilidad) / len(notas_estabilidad)

    promedio_modelo = sum(notas_modelo) / len(notas_modelo)

    nota_final = 0.8 * promedio_estabilidad + 0.1 * promedio_eficiencia + 0.1 * promedio_modelo

    visualizacion = f"Promedio Eficiencia: {promedio_eficiencia:.2f}\nPromedio Estabilidad: {promedio_estabilidad:.2f}\nPromedio Modelo: {promedio_modelo:.2f}\nNota Final: {nota_final:.2f}"

    return visualizacion
