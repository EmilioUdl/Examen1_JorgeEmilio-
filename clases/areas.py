class Areas:
    def __init__(self):
        self.base = 0
        self.altura = 0
        self.rect = 0
        self.tri = 0
        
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
    
    def rectangulo(self):
        self.rect = "Si la base del rectangulo es " + str(self.base) + " y su altura  es de " + str(self.altura) + ", el area sería " + (str(self.base * self.altura))

    def triangulo(self):
        self.tri = "Si la base del triangulo es " + str(self.base) + " y su altura  es de " + str(self.altura) + ", su area sería " + (str((self.base * self.altura)/2))

    def mostrarResultado(self):
        print(self.rect)
        print(self.tri)

