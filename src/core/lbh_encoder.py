"""Módulo de traducción de aserciones C2PA a tramas binarias LBH."""
import struct

class LBHEncoder:
    @staticmethod
    def encode_action_trama(opcode: int, timestamp: int) -> bytes:
        # Empaqueta OpCode (1B) + Timestamp Unix (8B)
        return struct.pack(">BQ", opcode, timestamp)
