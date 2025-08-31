from doctest import REPORT_UDIFF
from email import message
import tkinter as tk
from tkinter import messagebox

        
ventana = tk.Tk()
ventana.title("Conversor Basica de temperatura")



def calcular():
    if celcius_entry.get() or farenheit_entry.get() or kelvin_entry.get():
        try:
 

            if celcius_entry.get():
                ce = float(celcius_entry.get())
                fa = (ce * 9 / 5) + 32
                kel = ce + 273.15
                farenheit_entry.delete(0, tk.END)
                farenheit_entry.insert(0, str(round(fa,2)))
                kelvin_entry.delete(0, tk.END)
                kelvin_entry.insert(0, str(round(kel, 2)))

            elif farenheit_entry.get():
                fa = float(farenheit_entry.get())
                ce = (fa - 32) * 5 / 9
                kel = ce + 273.15
                celcius_entry.delete(0, tk.END)
                celcius_entry.insert(0, str(round(ce, 2)))
                kelvin_entry.delete(0, tk.END)
                kelvin_entry.insert(0, str(round(kel, 2)))

            elif kelvin_entry.get():
                kel = float(kelvin_entry.get())
                fa = (ce * 9 / 5) + 32
                ce = kel - 273.15
                celcius_entry.delete(0, tk.END)
                celcius_entry.insert(0, str(round(ce, 2)))
                kelvin_entry.delete(0, tk.END)
                kelvin_entry.insert(0, str(round(fa, 2)))

        except ValueError:
            messagebox.showwarning("Error", "Ingrese los valores para el calculo.")
        else:
            messagebox.showwarning("Advertencia", "Ingrese los valores para el calculo de temperatura.")

       

def limpiar():
    celcius_entry.delete(0, tk.END)
    farenheit_entry.delete(0, tk.END)
    kelvin_entry.delete(0, tk.END)
    messagebox.showinfo("Limpiar", "Campos limpiados correctamente")
    


tk.Label(ventana, text="Celsius").grid(row=0, column=0, padx=10, pady=10)
tk.Label(ventana, text="Farenheit").grid(row=1, column=0, padx=10, pady=10)
tk.Label(ventana, text="Farenheit").grid(row=2, column=0, padx=10, pady=10)


celcius_entry = tk.Entry(ventana)
farenheit_entry = tk.Entry(ventana)
kelvin_entry = tk.Entry(ventana)

celcius_entry.grid(row=0, column=1, padx=10, pady=10)
farenheit_entry.grid(row=1, column=1, padx=10, pady=10)
kelvin_entry.grid(row=2, column=1, padx=10, pady=10)

btn_calcular = tk.Button(ventana, text="Calcular", command=calcular)
btn_limpiar = tk.Button(ventana, text="limpiar", command=limpiar)

btn_calcular.grid(row=3, column=0, padx=10, pady=10)
btn_limpiar.grid(row=3, column=1, padx=10, pady=10)

ventana.mainloop()
