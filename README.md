# SafePay-OTP
1.- Descripción del proyecto 
SafePay-OTP es un sistema programado en lenguaje Python, el cual simula un compra y posteriormente la verificación de dicha compra mediante un código OTP. Con la finalidad de crear un capa de seguridad para verificar el monto de la compra y que el usuario valide dicha compra por medio de un código de seguridad 
2.- Integrantes
Jeremy Aidan Erazo Vareles
3.-Objetivo del sistema
Desarrollar un proceso de autenticación de compra mediante un código OTP, incorporando número de intentos y un temporizador para el controlar el tiempo para validar la transacción 
4.- Funcionalidades 
1.El sistema cuenta con las siguientes funcionalidades:
2.Generación del monto: crea un valor aleatorio que representa el monto de una compra.
3.Confirmación del monto: permite al usuario aceptar o rechazar el valor presentado.
4.Generación del código OTP: crea un código aleatorio de cuatro dígitos.
5.Validación del código: comprueba que el código ingresado coincida con el generado.
6.Límite de intentos: permite hasta tres oportunidades para confirmar el monto y tres intentos para validar el código OTP.
7.Temporizador: establece un tiempo máximo de 60 segundos para ingresar y validar el código.
8.Cancelación automática: cancela la transacción cuando se agotan los intentos o se termina el tiempo disponible.
Fecha
13 de diciembre del 2026
