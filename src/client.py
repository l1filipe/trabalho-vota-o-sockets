import socket
import threading
import struct
import json
import time

class ClienteEleitor:
    def __init__(self, host='localhost', porta_tcp=8080, grupo_udp='230.0.0.0', porta_udp=4446):
        self.host = host
        self.porta_tcp = porta_tcp
        self.grupo_udp = grupo_udp
        self.porta_udp = porta_udp

    def iniciar(self, titulo: str, candidato: str):
        threading.Thread(target=self._escutar_avisos_admin, daemon=True).start()
        time.sleep(0.5) 
        
        self._conectar_e_votar(titulo, candidato)

        # AQUI: O cliente agora fica aberto por 1 minuto esperando avisos UDP
        print("[CLIENTE] Aguardando boletins da administração... (60s)")
        time.sleep(60) 

    def _escutar_avisos_admin(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind(('', self.porta_udp))
        
        mreq = struct.pack("4sl", socket.inet_aton(self.grupo_udp), socket.INADDR_ANY)
        sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)

        while True:
            data, _ = sock.recvfrom(1024)
            msg = json.loads(data.decode('utf-8'))
            print(f"\n📢 [AVISO DA ADMINISTRAÇÃO recebido via UDP]: {msg.get('nota')}\n")

    def _conectar_e_votar(self, titulo: str, candidato: str):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((self.host, self.porta_tcp))
            
            print(f"[CLIENTE] Fazendo login com o título {titulo}...")
            s.sendall(json.dumps({"acao": "LOGIN", "titulo": titulo}).encode('utf-8'))
            
            lista = s.recv(1024).decode('utf-8')
            print(f"[CLIENTE] Candidatos na Urna: {lista}")
            time.sleep(1) 
            
            print(f"[CLIENTE] Votando em {candidato}...")
            s.sendall(json.dumps({"acao": "VOTAR", "candidato": candidato}).encode('utf-8'))
            
            resp = s.recv(1024).decode('utf-8')
            print(f"[CLIENTE] Resposta da Urna: {resp}")

if __name__ == "__main__":
    eleitor = ClienteEleitor()
    eleitor.iniciar(titulo="123456789", candidato="Alan Turing")