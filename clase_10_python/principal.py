from modelo_numero import numero
from vista import vista_formulario
from controlador import controlador 

obj_modelo = numero()
obj_vista = vista_formulario()
obj_controlador = controlador(obj_vista, obj_modelo)


