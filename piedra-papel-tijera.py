jugador1 = input("Hola Jugador1! que eliges? Piedra, Papel o tijera?: ")
jugador2 = input("Hola Jugador2! que eliges? Piedra, Papel o tijera?: ")

if jugador1 == jugador2:
    print("ha sido un empate")
elif (jugador1 == "piedra" and jugador2 == "tijeras") or (jugador1 == "papel" and jugador2 == "piedra") or (jugador1 == "tijeras" and jugador2 == "papel"):
    print("ha ganado el jugador 1")
else:
    print("ha ganado el jugador 2")