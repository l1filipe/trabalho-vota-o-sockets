import socket
import json

class AdministradorSistema:
    def __init__(self, grupo_udp='230.0.0.0', porta_udp=4446):
        self.grupo_udp = grupo_udp
        self.porta_udp = porta_udp

    def enviar_aviso_multicast(self, mensagem: str):
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
        # Define o TTL (Time to Live) do pacote UDP para não vazar da rede local
        sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 2)
        
        payload = json.dumps({"nota": mensagem})
        sock.sendto(payload.encode('utf-8'), (self.grupo_udp, self.porta_udp))
        print(f"[ADMIN] Aviso disparado para toda a rede ({self.grupo_udp}:{self.porta_udp})")

if __name__ == "__main__":
    admin = AdministradorSistema()
    print("Enviando boletim urgente...")
    admin.enviar_aviso_multicast("Atenção eleitores! Faltam apenas 10 segundos para a urna fechar!")