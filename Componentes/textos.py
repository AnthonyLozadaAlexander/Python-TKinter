from tkinter import *

window = Tk()
window.title("Bienvenido")
window.geometry("600x400") # ancho x alto

texto = Label(
    window, 
    text= "Bienvenido a la ventana de prueba", #texto a mostrar 
    bg = "#fdf0d5",  # fondo
    fg = "black",  # color de texto
    font=("Miracode", 12), # tipo y tamaño de letra
    width = "40",  # ancho
    height = "10",) # alto
    

texto.pack() # empaquetar el texto en la ventana
window.mainloop()