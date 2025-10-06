import numpy as np

class Areas:
    def __init__(self):
        self.radio = 0
        self.base = 0
        self.altura = 0
        self.rect = 0
        self.tri = 0
        self.resultado = 0
        #testo
    def leerNumeros(self):
        while True:
            try:
                self.base = int(input("La base de la figura:"))
                break
            except Exception:
                print("Número inválido")
                continue
        while True:
            try:
                self.altura = int(input("La altura de la figura:"))
                break
            except Exception:
                print("Número inválido")
                continue  
        while True:
            try:
                self.radio = float(input("El radio de la figura:"))
                break
            except Exception:
                print("Número inválido")
                continue  

    
    def rectangulo(self):
        self.rect = "Si la base del rectangulo es " + str(self.base) + " y su altura  es de " + str(self.altura) + ", el area sería " + (str(self.base * self.altura))

    def triangulo(self):
        self.tri = "Si la base del triangulo es " + str(self.base) + " y su altura  es de " + str(self.altura) + ", su area sería " + (str((self.base * self.altura)/2))

    def circulo(self):
        self.resultado = "Si el radio del circulo es " + str(self.radio) + "Su area sería " + (str((self.radio**2)*np.pi))

    def mostrarResultado(self):
        print(self.rect)
        print(self.tri)
        print(self.resultado)

