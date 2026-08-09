import json
import os
from pathlib import Path

try:
    import lbh_c2pa_native
    HAS_PYO3_NATIVE = True
except ImportError:
    HAS_PYO3_NATIVE = False
    import subprocess


class C2PAMemoryBridge:
    """
    Puente de alto rendimiento C2PA-LBH. 
    Usa PyO3 para ejecución en memoria y cae a Subprocess CLI solo como respaldo.
    """
    def __init__(self, c2patool_path: str = "c2patool"):
        self.c2patool_path = c2patool_path
        self.use_native = HAS_PYO3_NATIVE

    def read_manifest_bytes(self, binary_data: bytes) -> dict:
        """Extrae el manifiesto C2PA procesando el buffer directamente en RAM."""
        if self.use_native:
            try:
                raw_json = lbh_c2pa_native.read_manifest_from_bytes(binary_data)
                return json.loads(raw_json)
            except Exception as e:
                raise RuntimeError(f"[PyO3 Native Error] {e}")
        else:
            raise NotImplementedError(
                "Invocación por buffers requiere módulo nativo PyO3. "
                "Use read_manifest_file() para fallback CLI."
            )

    def read_manifest_file(self, file_path: str) -> dict:
        """Lee el manifiesto desde disco con lectura nativa en memoria o CLI fallback."""
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Archivo no encontrado: {file_path}")

        if self.use_native:
            with open(file_path, "rb") as f:
                return self.read_manifest_bytes(f.read())
        
        # Fallback a CLI via subprocess
        cmd = [self.c2patool_path, file_path]
        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode != 0:
            raise RuntimeError(f"[Subprocess CLI Error] {result.stderr}")

        return json.loads(result.stdout)


if __name__ == "__main__":
    bridge = C2PAMemoryBridge()
    print(f"[*] C2PA Memory Bridge inicializado. Modo Nativo PyO3: {bridge.use_native}")
