from fichas_del_juego.jugador import JugadorDelJuego

class GestorPartida:
    def __init__(self):
        self.jugadores = []

    def anadirJugador(self, nombre, rol_asignado):
        '''Añade el jugador especificado a la lobos_vivosa y le aplica la clase jugador_del_juego'''
        self.jugadores.append(JugadorDelJuego(nombre, rol_asignado))

    def VotacionDia(self, NombreVotado):
        '''Supone el final de una votacion para cambiar la variable esta_vivo a falso para un jugador especificado si esa variable era true'''
        for j in self.jugadores:
            if j.Nombre == NombreVotado:
                if j.esta_vivo:
                    j.esta_vivo = False
                    return "El pueblo ha linchado a " + NombreVotado + " en la hoguera."
        return "Nadie fue linchado."

    def ComprobarVictoria(self):
        '''Comprueba que equipo gana dependiendo en cual rol queda vivo'''

        lobos_vivos = sum(1 for j in self.jugadores if j.rol == "lobo" and j.esta_vivo)
        aldeanos_vivos = sum(1 for j in self.jugadores if j.rol != "lobo" and j.esta_vivo)

        if lobos_vivos >= aldeanos_vivos:
            return "¡Victoria de los Lobos!"
        elif lobos_vivos == 0:
            return "¡Victoria de los Aldeanos!"
        return "La partida debe continuar..."