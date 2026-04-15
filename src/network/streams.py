import struct
from models.entidades import Candidato

class CandidatoOutputStream:
    def __init__(self, candidatos: list, num_objetos: int, bytes_por_atributo: int, destino):
        self.candidatos = candidatos
        self.num_objetos = num_objetos
        self.bytes_por_atributo = bytes_por_atributo
        self.destino = destino 

    def enviar_dados(self):
        self.destino.write(struct.pack('>I', self.num_objetos))
        self.destino.write(struct.pack('>I', self.bytes_por_atributo))

        for i in range(self.num_objetos):
            c = self.candidatos[i]
            
            self._escrever_string_fixa(c.nome)
            self._escrever_string_fixa(c.partido)
            
            self.destino.write(struct.pack('>I', c.numero))
            
        if hasattr(self.destino, 'flush'):
            self.destino.flush()

    def _escrever_string_fixa(self, texto: str):
        bytes_texto = texto.encode('utf-8')
        
        buffer = bytes_texto[:self.bytes_por_atributo].ljust(self.bytes_por_atributo, b'\x00')
        
        self.destino.write(buffer)
class CandidatoInputStream:
    def __init__(self, origem):
        self.origem = origem

    def ler_dados(self):
        self.num_objetos = struct.unpack('>I', self.origem.read(4))[0]
        self.bytes_por_atributo = struct.unpack('>I', self.origem.read(4))[0]

        recebidos = []
        for _ in range(self.num_objetos):
            nome = self._ler_string_fixa()
            partido = self._ler_string_fixa()
            numero = struct.unpack('>I', self.origem.read(4))[0]
            
            recebidos.append(Candidato(nome, partido, numero))
            
        return recebidos

    def _ler_string_fixa(self) -> str:
        buffer = self.origem.read(self.bytes_por_atributo)
        return buffer.decode('utf-8').rstrip('\x00')