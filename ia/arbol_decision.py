class NodoDecision:
    def __init__(self, pregunta=None, rama_si=None, rama_no=None, resultado=None):
        self.pregunta = pregunta
        self.rama_si = rama_si
        self.rama_no = rama_no
        self.resultado = resultado # Solo para hojas

def clasificar(fila, nodo):
    """Clasifica una fila de datos siguiendo el árbol."""
    if nodo.resultado is not None:
        return nodo.resultado
    
    # Supongamos que la pregunta es (indice, valor_umbral)
    indice, umbral = nodo.pregunta
    if fila[indice] >= umbral:
        return clasificar(fila, nodo.rama_si)
    else:
        return clasificar(fila, nodo.rama_no)

if __name__ == "__main__":
    # Ejemplo: ¿Debo salir a correr?
    # Atributos: [Temperatura, ¿Hay Lluvia? (1=Si, 0=No)]
    # Regla: Si Temp >= 20 y No Llueve -> SI
    
    # Árbol construido manualmente para el ejemplo:
    hoja_si = NodoDecision(resultado="SÍ, sal a correr")
    hoja_no = NodoDecision(resultado="NO, quédate en casa")
    
    # Pregunta: ¿Llueve? (Indice 1, Umbral 0.5)
    pregunta_lluvia = (1, 0.5)
    sub_arbol_lluvia = NodoDecision(pregunta=pregunta_lluvia, rama_si=hoja_no, rama_no=hoja_si)
    
    # Pregunta principal: ¿Temp >= 20? (Indice 0, Umbral 20)
    raiz = NodoDecision(pregunta=(0, 20), rama_si=sub_arbol_lluvia, rama_no=hoja_no)

    # Pruebas
    dia1 = [25, 0] # Caluroso y sin lluvia
    dia2 = [15, 0] # Frío
    dia3 = [30, 1] # Caluroso pero lloviendo

    print(f"Día 1 (25°C, No llueve): {clasificar(dia1, raiz)}")
    print(f"Día 2 (15°C, No llueve): {clasificar(dia2, raiz)}")
    print(f"Día 3 (30°C, Sí llueve): {clasificar(dia3, raiz)}")
