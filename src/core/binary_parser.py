"""
Módulo para la extracción de aserciones de contenedores multimedia (JUMBF/C2PA).

NOTA IMPORTANTE: Este es un escáner heurístico basado en búsqueda de patrones de
bytes (marcadores de caja JUMBF y CBOR), NO un parser completo del árbol de cajas
conforme a ISO 19566-5. Detecta presencia real de contenedores C2PA y decodifica
payloads CBOR cuando los encuentra, pero no interpreta la jerarquía completa de
cajas ni las banderas de toggle bit por bit.

Para validación de producción con cumplimiento total de la especificación C2PA,
se recomienda la librería oficial: https://github.com/contentauth/c2pa-python
"""
from pathlib import Path


class C2PABinaryParser:
    JUMBF_MARKER = b"jumb"
    CBOR_MARKER = b"cbor"
    C2PA_LABEL_HINT = b"c2pa"

    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def _read_bytes(self) -> bytes:
        if not self.file_path.exists():
            raise FileNotFoundError(f"Archivo no encontrado: {self.file_path}")
        return self.file_path.read_bytes()

    def has_c2pa_manifest(self) -> bool:
        """Detecta heurísticamente si el archivo contiene un contenedor JUMBF con manifiesto C2PA."""
        data = self._read_bytes()
        return self.JUMBF_MARKER in data and self.C2PA_LABEL_HINT in data

    def extract_assertions(self) -> dict:
        """
        Intenta localizar y decodificar el primer payload CBOR cercano a una
        etiqueta 'c2pa' dentro del archivo. Si no hay manifiesto C2PA real,
        lo reporta explícitamente en vez de inventar datos.
        """
        data = self._read_bytes()

        if not self.has_c2pa_manifest():
            return {
                "found": False,
                "reason": "No se detectó contenedor JUMBF/C2PA en el archivo.",
                "file": str(self.file_path),
                "size_bytes": len(data),
            }

        cbor_idx = data.find(self.CBOR_MARKER)
        if cbor_idx == -1:
            return {
                "found": True,
                "reason": "Contenedor C2PA detectado, pero no se localizó payload CBOR decodificable.",
                "file": str(self.file_path),
            }

        payload_start = cbor_idx + len(self.CBOR_MARKER)
        raw_payload = data[payload_start:payload_start + 4096]

        try:
            import cbor2
            decoded = cbor2.loads(raw_payload)
            return {
                "found": True,
                "file": str(self.file_path),
                "decoded_cbor": decoded,
            }
        except Exception as e:
            return {
                "found": True,
                "file": str(self.file_path),
                "reason": f"CBOR detectado pero no se pudo decodificar limpiamente: {e}",
                "raw_preview_hex": raw_payload[:64].hex(),
            }
