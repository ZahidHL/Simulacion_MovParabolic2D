import math

# Abrir archivos para guardar informacion
archivo = open("2Parabolico.xyz","w")
archiva = open("2Parabolico.dat","w")

print("    ")

# Leer informacion de dos cuerpos
print("Datos para el primer cuerpo:")
v01 =    float(input('v0:    '))
theta1 = float(input('theta: '))
x01 =    float(input('x0:    '))
y01 =    float(input('y0:    '))

print("\nDatos para el segundo cuerpo:")
v02 =    float(input('v0:    '))
theta2 = float(input('theta: '))
x02 =    float(input('x0:    '))
y02 =    float(input('y0:    '))

n = int(input('\nnpasos: '))
print("    ")

# Procedimiento
fact = math.pi/180.0
grave = 9.81

# Angulos a radianes
theta1_rad = theta1 * fact
theta2_rad = theta2 * fact

# Componentes de velocidad para ambos cuerpos
v0x1 = v01 * math.cos(theta1_rad)
v0y1 = v01 * math.sin(theta1_rad)
v0x2 = v02 * math.cos(theta2_rad)
v0y2 = v02 * math.sin(theta2_rad)

# Alcance máximo y altura máxima para ambos cuerpos
xmax1 = (v01 * v01 / (2.0 * grave)) * math.sin(2.0 * theta1_rad)
ymax1 = (v01 * v01 / (2.0 * grave)) * math.sin(theta1_rad) * math.sin(theta1_rad)

xmax2 = (v02 * v02 / (2.0 * grave)) * math.sin(2.0 * theta2_rad)
ymax2 = (v02 * v02 / (2.0 * grave)) * math.sin(theta2_rad) * math.sin(theta2_rad)

# Se muestran algunos resultados
print("\nResultados para el cuerpo 1:")
print("xmax = " + str(xmax1))
print("ymax = " + str(ymax1))

print("\nResultados para el cuerpo 2:")
print("xmax = " + str(xmax2))
print("ymax = " + str(ymax2))

# Calcular las coordenadas X,Y,Z para ambos cuerpos
dt = 0.05 
tiempo = 0.0

for i in range(0, n + 1, 1):
    archivo.write(str(2) + '  ' + '\n');
    archivo.write(str('    ') + '  ' + '\n');
    
    # Posiciones de ambos cuerpos
    x1 = (x01 + v0x1 * tiempo)
    y1 = (y01 + v0y1 * tiempo - 0.5 * tiempo * tiempo * grave)
    x2 = (x02 + v0x2 * tiempo)
    y2 = (y02 + v0y2 * tiempo - 0.5 * tiempo * tiempo * grave)
    z = 0
    
    # Escribir datos en los archivos
    if y1 >= 0 and y2 >= 0:
        archivo.write("H" + ' ' + str(x1) + ' ' + str(y1) + ' ' + str(z) + '\n')
        archivo.write("C" + ' ' + str(x2) + ' ' + str(y2) + ' ' + str(z) + '\n')
        
    if y1 >= 0.0:
        archiva.write(str(x1) + ' ' + str(y1) + '\n')
    
    tiempo += dt

archiva.write(' \n')

tiempo = 0.0
for i in range(0, n + 1, 1):
    x2 = (x02 + v0x2 * tiempo)
    y2 = (y02 + v0y2 * tiempo - 0.5 * tiempo * tiempo * grave)
    
    # Escribir coordenadas del objeto 2 en archiva
    if y2 >= 0.0:
        archiva.write(str(x2) + ' ' + str(y2) + '\n')
    
    tiempo += dt

# Cerrar los archivos
archivo.close()
archiva.close()

print("\nArchivo 2Parabolico.xyz generado")
print("Archivo 2Parabolico.dat generado")
