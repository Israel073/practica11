def tortuga(tortuga, espacio, huellas):
if huellas > 0:
tortuga.stamp()
espacio = espacio + 3
tortuga.forward(espacio)
tortuga.right(24)
tortuga(tortuga, espacio, huellas-1)