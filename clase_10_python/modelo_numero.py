class numero:
    def __init__(self):
        self.numero = ""
    
    def get_numero(self): 
        return self.numero
    
    def set_numero(self):
        self.numero = nuevo_numero

    def validar_par(self):
        if self.numero % 2 == 0:
            mensaje = "numero par"
        else:
            mensaje = "numero es impar"

            return mensaje