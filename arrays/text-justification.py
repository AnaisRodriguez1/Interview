from typing import List

words = ["This", "is", "an", "example", "of", "text", "justification."]
maxWidth = 16

def fullJustify(words, maxWidth):
    """
    Justifica texto completamente (alineado izquierda y derecha).
    
    Args:
        words: Lista de palabras a formatear
        maxWidth: Ancho máximo de cada línea
    
    Returns:
        Lista de líneas justificadas
    """
    resultado = []
    i = 0
    
    while i < len(words):
        # Paso 1: Determinar qué palabras caben en esta línea
        palabras_linea = [words[i]]
        longitud_linea = len(words[i])
        i += 1
        
        # Agregar palabras de forma codiciosa mientras quepan (con al menos 1 espacio entre ellas)
        while i < len(words) and longitud_linea + 1 + len(words[i]) <= maxWidth:
            palabras_linea.append(words[i])
            longitud_linea += 1 + len(words[i])  # +1 por el espacio
            i += 1
        
        # Paso 2: Formatear la línea según el caso
        if i == len(words):  
            # ÚLTIMA LÍNEA: justificar a la izquierda solamente
            linea = ' '.join(palabras_linea)
            linea += ' ' * (maxWidth - len(linea))
            
        elif len(palabras_linea) == 1:  
            # UNA SOLA PALABRA: justificar a la izquierda
            linea = palabras_linea[0] + ' ' * (maxWidth - len(palabras_linea[0]))
            
        else:  
            # LÍNEA NORMAL: justificar completamente (izquierda y derecha)
            
            # Calcular espacios totales necesarios
            total_caracteres = sum(len(palabra) for palabra in palabras_linea)
            espacios_totales = maxWidth - total_caracteres
            huecos = len(palabras_linea) - 1  # espacios entre palabras
            
            # Distribuir espacios uniformemente
            espacios_por_hueco = espacios_totales // huecos
            espacios_extra = espacios_totales % huecos  # estos van a la izquierda
            
            # Construir la línea
            linea = ''
            for j, palabra in enumerate(palabras_linea):
                linea += palabra
                if j < huecos:
                    # Espacios base + 1 extra si corresponde (de izquierda a derecha)
                    espacios = espacios_por_hueco + (1 if j < espacios_extra else 0)
                    linea += ' ' * espacios
        
        resultado.append(linea)
    print(resultado)
    return resultado


fullJustify(words,maxWidth)