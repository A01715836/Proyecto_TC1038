def aprobados(datos):
    """funcion para saber que estudiantes aprobaron"""
    
    aprobados = []
    for fila in datos:
        if fila[4] > 7:
            aprobados.append(fila[0])
            
    return aprobados 