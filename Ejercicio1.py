import datetime

# Definimos una lista de notas
notas = [8, 7, 9, 6, 10, 5, 2, 4]

# Utilizamos la filter() combinada de una funcion lambda para filtrar las notas aprobadas (mayores o iguales a 7)
notas_aprobadas = list(filter(lambda nota: nota >= 7, notas))

# Obtenemos la fecha actual del sistema utilizanfo la libreria datetime
fecha = datetime.datetime.now()

print(f"Notas aprobadas: {notas_aprobadas}")
print(f"Reporte generado el: {fecha}")