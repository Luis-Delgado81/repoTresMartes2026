from funciones import registrar_grupo, evaluar_grupo

# Llamemos y utilicemos la funcion registrar grupo

grupo_a =registrar_grupo("Grupo A", 2)

print(grupo_a)

resultado_uno = evaluar_grupo(grupo_a, [4,2.5,3.0,4.5,5.0], [3,3.0,4.0,4.5], [5,4.5,4.0,3.5,4.0])  

print(resultado_uno)