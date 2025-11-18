#set 1 1
grupo_a = {"Ana", "Luis", "Carlos", "Marta"}
grupo_b = {"Marta", "Jorge", "Carlos", "Lucía"}
comunes = grupo_a & grupo_b
print("Estudiantes en ambos grupos:", comunes)






















# set 1 2
numeros = {3, 6, 9, 12, 15}
print("¿El número 9 está en el conjunto?:",
       9 in numeros)


# set 1 3
palabra = {"o","n"}
letras_unicas = set(palabra)
print("Letras únicas:", letras_unicas)
print("Cantidad:", len(letras_unicas))









# set 2 1
aprobados = {"Matemática", "Física"}
disponibles = {"Matemática", "Física", "Programación", "Bases de Datos"}
pendientes = disponibles - aprobados
print("Cursos pendientes:", pendientes)









# set 2 2
area_ventas = {"José", "Carla", "Marta"}
area_marketing = {"Marta", "Jorge", "Ana"}
total = area_ventas | area_marketing
print("Empleados totales:", total)











#set 3 1


usuarios = {"admin", "juan", "maria"}
usuarios.add("sofia")
print("Usuarios actualizados:", usuarios)









#set 3 2

colores = {"rojo", "verde", "azul"}
colores.discard("amarillo")
print("Colores actuales:", colores)












#set 4 1
activos = {"Ana", "Carlos", "Luis", "Beatriz"}
morosos = {"Carlos", "Beatriz"}
buenos_clientes = activos - morosos
print("Clientes activos y al día:", buenos_clientes)













#set 4 2

gripe = {"fiebre", "tos", "dolor de cabeza"}
covid = {"tos", "fiebre", "cansancio", "pérdida del olfato"}
comunes = gripe & covid
print("Síntomas comunes:", comunes)










#Diccionarios 1 1

persona = {"nombre": "Lucía", "edad": 25, "ciudad": "La Paz"}
print("Nombre:", persona["nombre"])
print("Edad:", persona["edad"])






#Diccionarios 1 2
empleado = {"nombre": "Carlos", "edad": 30, "cargo": "Analista"}
empleado["edad"] = 31
print("Datos actualizados:", empleado)








#Diccionarios 2 1
auto = {"marca": "Toyota", "modelo": "Corolla"}
print("Año:", auto.get("año", "No especificado"))





#Diccionarios 2 2
usuario = {"nombre": "Rosa", "correo": "rosa@mail.com", "activo": True}
usuario.pop("correo", None)
print(usuario)





#Diccionarios 3 1
estudiante = {"nombre": "Andrés", "notas": {"parcial": 80, "final": 90}}
print("Nota final:", estudiante["notas"]["final"])





#Diccionarios 3 2
producto = {"nombre": "Teclado", "stock": 0}
print("Disponible" if producto["stock"] > 0 else "Agotado")





#diccionarios 4 1
usuarios = {"admin": "1234", "user": "abcd"}
login = {"usuario": "admin", "clave": "1234"}
print("Acceso permitido" if usuarios.get(login["usuario"]) == login["clave"] else "Acceso denegado")




#diccionarios 4 2
precios1 = {"pan": 2.5, "leche": 4.0}
precios2 = {"pan": 2.5, "leche": 4.0}
print("¿Listas de precios iguales?:", precios1 == precios2)


