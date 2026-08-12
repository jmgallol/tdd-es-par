#Intencionalmente vacío o sin la función "es_par" para provocar RED
def es_par(n:int) -> bool:
    """Devuelve Treu si 'n' es un número par; en casocontrario, Flase. Un entero es par cuando el residuo entre 2 es 0"""
    return (n % 2) == 0
    
        
def es_multiplo_de(n: int,m: int) ->bool:
    """Devuelve Treu si 'n' es umúlyiplo de 'm'; en casocontrario, Flase. Un entero es multiplo del otro cuando el residuo es igual a 0"""
    if(m == 0):
        return False

    return n % m == 0


   

    