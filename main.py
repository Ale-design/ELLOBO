from reglas_del_juego import gestorPartida
from reglas_del_juego import ROL

juego = gestorPartida()
juego.anadirJugador("Nacho", ROL[0])
juego.anadirJugador("Elena", ROL[1])
juego.anadirJugador("Carlos", ROL[2])
juego.anadirJugador("Emiliano", ROL[2])

print(juego.jugadores[0].AccionNocturna(juego.jugadores[2]))
print(juego.jugadores[1].AccionNocturna(juego.jugadores[3]))
print(juego.VotacionDia(juego.jugadores[0]))
print(juego.ComprobarVictoria())
