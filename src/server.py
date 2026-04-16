import socket
import threading
import json
import time

class ServidorVotacao:
    # AQUI: Aumentamos o tempo padrão para 60 segundos
    def __init__(self, porta_tcp=8080, tempo_votacao=60):
        self.porta_tcp = porta_tcp
        self.tempo_votacao = tempo_votacao
        self.votos = {"Ada Lovelace": 0, "Alan Turing": 0}
        self.prazo_encerrado = False

    def iniciar(self):
        threading.Thread(target=self._contador_prazo, daemon=True).start()

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            s.bind(('localhost', self.porta_tcp))
            s.listen()
            
            print(f"[SERVIDOR] Urna iniciada na porta {self.porta_tcp}.")
            print(f"[SERVIDOR] A eleição vai durar exatamente {self.tempo_votacao} segundos!\n")

            while True:
                conn, addr = s.accept()
                threading.Thread(target=self._atender_eleitor, args=(conn, addr), daemon=True).start()

    def _contador_prazo(self):
        time.sleep(self.tempo_votacao)
        self.prazo_encerrado = True
        print("\n" + "="*50)
        print(f"[SERVIDOR] URNA FECHADA PELO TEMPO LIMITE!")
        print(f"[SERVIDOR] Resultados finais: {self.votos}")
        print("="*50 + "\n")

    def _atender_eleitor(self, conn, addr):
        with conn:
            try:
                dados_iniciais = conn.recv(1024).decode('utf-8')
                if not dados_iniciais: return
                req = json.loads(dados_iniciais)

                if req.get("acao") == "LOGIN":
                    print(f"[SERVIDOR] Eleitor {req.get('titulo')} conectou do IP {addr}")
                    
                    resposta_lista = json.dumps({"candidatos": list(self.votos.keys())})
                    conn.sendall(resposta_lista.encode('utf-8'))

                    dados_voto = conn.recv(1024).decode('utf-8')
                    if not dados_voto: return
                    voto_req = json.loads(dados_voto)

                    if self.prazo_encerrado:
                        erro = json.dumps({"status": "ERRO", "msg": "Votação encerrada! Seu voto não foi computado."})
                        conn.sendall(erro.encode('utf-8'))
                        return

                    if voto_req.get("acao") == "VOTAR":
                        candidato = voto_req.get("candidato")
                        if candidato in self.votos:
                            self.votos[candidato] += 1
                            
                            sucesso = json.dumps({"status": "OK", "msg": f"Voto para {candidato} computado com sucesso!"})
                            conn.sendall(sucesso.encode('utf-8'))
            except Exception as e:
                print(f"[SERVIDOR] Erro na comunicação com {addr}: {e}")

if __name__ == "__main__":
    servidor = ServidorVotacao()
    servidor.iniciar()