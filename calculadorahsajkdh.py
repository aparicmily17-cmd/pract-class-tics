#Calculadora boton
import tkinter as tk
from tkinter import messagebox
import math
def sumar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    resultado=num1+num2
    messagebox.showinfo("sumar",f"Resultado de la suma es: {resultado}")
def restar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    resultado=num1-num2
    messagebox.showinfo("restar",f"Resultado de la resta es: {resultado}")
def multiplicacion():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    resultado=num1*num2
    messagebox.showinfo("multiplicacion",f"Resultado de la multiplicación es: {resultado}")
def division():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    resultado=num1/num2
    messagebox.showinfo("division",f"Resultado de la división es: {resultado}")
def raizPrimernum():
    num1=float(caja_num1.get())
    resultado=math.sqrt(num1)
    messagebox.showinfo("raizprimernum",f"Resultado de la raíz es: {resultado}")
def potencia():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    resultado=math.pow(num1,num2)
    messagebox.showinfo("potencia",f"Resultado de la potencia es: {resultado}")
#Crear ventana
ventana=tk.Tk()
ventana.title("Calculadora")
etiqueta=tk.Label(ventana, text="Numero1")
etiqueta.grid(row=0, column=0, padx=5, pady=2)
etiqueta=tk.Label(ventana, text="Numero 2")
etiqueta.grid(row=0, column=1,padx=5, pady=2)
#Crear entrada de texto
caja_num1=tk.Entry(ventana, width=20)
caja_num1.grid(row=1, column=0, padx=10, pady=10)
caja_num2=tk.Entry(ventana, width=20)
caja_num2.grid(row=1, column=1, padx=10, pady=10)
#Boton
boton_sumar=tk.Button(ventana, text="Sumar", width=10, command=sumar )
boton_sumar.grid(row=2, column=0, padx=5, pady=5)
boton_restar=tk.Button(ventana, text="Restar", width=10, command=restar)
boton_restar.grid(row=3, column=0, padx=5, pady=5)
boton_multiplicar=tk.Button(ventana, text="Multiplicar", width=10, command=multiplicacion )
boton_multiplicar.grid(row=2, column=1, padx=5, pady=5)
boton_dividir=tk.Button(ventana, text="Restar", width=10, command=division )
boton_dividir.grid(row=3, column=1, padx=5, pady=5)
boton_raizPrimernum=tk.Button(ventana, text="Raiz", width=10, command=raizPrimernum )
boton_raizPrimernum.grid(row=4, column=0, padx=5, pady=5)
boton_potencia=tk.Button(ventana, text="potencia", width=10, command=potencia )
boton_potencia.grid(row=4, column=1, padx=5, pady=5)
#Iniciar grafica
ventana.mainloop()