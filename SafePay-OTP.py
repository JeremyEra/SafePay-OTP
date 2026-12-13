#Importamos la librería random para generar números aleatorios
import random
#Se genera el valor a pagar 
dolares = random.uniform(0.0, 10000.0)
#Nos llega un mensaje del valor a pagar 
print("El valor a pagar es: ${:,.2f}".format(dolares))
#Si el valor es correcto, se genera el código OTP
print("¿Este valor es correcto?:(s/n)")
respuesta = input()
#Permitimos 3 intentos 
intentos_valor = 0
max_intentos = 2

while respuesta != "s" and intentos_valor < max_intentos:
    intentos_valor += 1

    dolares = random.uniform(0.0, 10000.0)
    print("El valor a pagar es: ${:,.2f}".format(dolares))
    print("¿Este valor es correcto?:(s/n)")
    respuesta = input()
if respuesta == "s":
#Importamos las librerías para la alarma y para cerrar el programa
    import threading
    import os
#Función que se ejecuta cuando se acaba el tiempo
    def cancelar():
        print("\nTiempo agotado, transacción cancelada", flush=True)
        os._exit(0)  #Cierra el programa aunque esté esperando en el input
#Iniciamos el temporizador 
    duracion = 60
    print("Tiene:", duracion, "segundos para ingresar el código")
    codigo = random.randint(1000,9999)
    print("Su código de confirmación es: " + str(codigo))
    temporizador = threading.Timer(duracion, cancelar)
    temporizador.start()
    #Escribimos el código de confirmación
    escribir_codigo = input("Ingrese el código de confirmación: ")
    #Permitimos 3 intentos para el código OTP
    intentos = 1
    maxi_intentos = 3
    
    while escribir_codigo != str(codigo) and intentos < maxi_intentos: 
        print ("Código incorrecto, intente nuevamente")
        intentos += 1
        escribir_codigo = input ("Ingrese el código de confirmación: ")

    #Apagamos la alarma porque ya terminó de escribir
    temporizador.cancel()
        
    if escribir_codigo == str(codigo):
        #Finaliza el proceso de pago
        print("Transacción realizada con éxito. ")
    else:
        print( "Código incorrecto, transacción cancelada.")
        
else: 
    print("Transacción cancelada.")
    