import json

def mostrar_datos(dat):
	print(f"""Tus datos: 
		Tu nombre: {dat["nombre"]} {dat["apellido"]} 
		Tu edad: {dat["edad"]} 
		Tu sexo: {dat["sexo"]} 
		Tu grado: {dat["grado"]}""")

def guardar_archivo(dat):

	with open("datos.json","w") as archivo:
		json.dump(dat,archivo)	

	print("Información guardada exitosamente!")
	mostrar_datos(dat)

	print("Presione enter para salir...")
	input()

def quieres_guardar(dat):

	guardar_datos = input("Quieres guardar tus datos? (S/n): ")

	if guardar_datos == "S" or guardar_datos == "s":
		guardar_archivo(dat)
	elif guardar_datos == "N" or guardar_datos == "n":
		print("Que tengas un feliz día, adiós!")
		input()
	else:
		print("vuelva a ingresar su respuesta: ")
		quieres_guardar(dat)

def quieres_actualizar(dat):

	actualizar_datos = input("Quieres actualizar tus datos? (S/n): ")

	if actualizar_datos == "S" or actualizar_datos == "s":
		ingreso_datos()
	elif actualizar_datos == "N" or actualizar_datos == "n":
		print(f"Que tengas un feliz día, adiós!")
		input()
		
	else:
		print("vuelva a ingresar su respuesta: ")
		quieres_actualizar(dat)	




def ingreso_datos():

	nombre = input("Ingresa tu nombre: ")
	apellido = input("Ingresa tu apellido: ")

	print(f"Bienvenido: {nombre} {apellido}")

	edad = input("Ingresa tu edad: ")

	sexo = input("Ingresa tu sexo: ")

	grado = input("Ingresa tu grado: ")

	datos = {"nombre completo": nombre + " " + apellido,
			"nombre" : nombre,
			"apellido": apellido,
			"edad":edad,
			"sexo": sexo,
			"grado": grado}

	mostrar_datos(datos)

	quieres_guardar(datos)

try:

	with open("datos.json","r") as archivo:
		datos_guardados = json.load(archivo)

	datos = datos_guardados

	mostrar_datos(datos)

	quieres_actualizar(datos)

except:

	print(f"""No hay datos guardados
se preguntarán sus datos a continuación
									""")
	ingreso_datos()