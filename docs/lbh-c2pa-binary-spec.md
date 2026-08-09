# Mapeo de CBOR/JUMBF a Tramas Binarias LBH

C2PA utiliza contenedores CBOR (Concise Binary Object Representation) dentro de cajas JUMBF. LBH comprime este esquema a encabezados binarios estáticos para microcontroladores y dispositivos IoT.

## Mapeo de OpCodes LBH:
- `0xA1`: ACTION_GEN (Aserción de Creación/IA)
- `0xA2`: HASH_BIND (Digest de Integridad SHA-256)
- `0xA3`: SOVEREIGN_CLAIM (Manifiesto de Estado)
- `0xA4`: NODE_SIGN (Firma Ed25519 del Nodo)
