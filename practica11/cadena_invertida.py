def cadena_invertida(cad, posicion) :
    if posicion == len(cad):
        return
    cadena_invertida(cad, pos + 1)
    print(cad[pos])

us= input("Escribe algo, por favor:  ")
cadena_invertida(us, 0)

