class vista_formulario:
    def __init__(self):
        self.nombre_modulo = "validar numeros"
        self.texto_pregunta = "digite el numero"
        self.campo_numero = ""
    
    def hacer_campo(self):
        print(self.nombre_modulo)
        print(self.texto_pregunta)
        self.campo_numero = int(input())

        return self.campo_numero
    

    def imprimir_resultado(self, dato_mensaje):
        print(dato_mensaje)