# lbh-c2pa-bridge

Infraestructura de verificación soberana entre nodos **HormigasAIS** utilizando la semántica del estándar C2PA como lenguaje de interoperabilidad conceptual.

## Visión
A diferencia del modelo C2PA centralizado que depende de Autoridades Certificadoras (CA) tradicionales, **lbh-c2pa-bridge** implementa una Red de Confianza Soberana (Web of Trust / Local Ledger). Los nodos Edge emiten, transmutan a tramas binarias LBH y validan firmas criptográficas Ed25519 de forma local sin depender de infraestructura centralizada.

## Estado del Proyecto
La firma y verificación Ed25519 son criptográficamente reales (implementadas con [PyNaCl](https://pynacl.readthedocs.io/)), validadas mediante pruebas unitarias que incluyen detección de manipulación de payload (`test_tampered_payload_fails`) y rechazo de nodos no confiables.

## Arquitectura de Directorios
- `docs/`: Especificación técnica del protocolo binario LBH y modelo de confianza.
- `src/core/`: Parseo de metadatos C2PA/JUMBF y codificación a tramas LBH.
- `src/crypto/`: Criptografía Ed25519 y validación contra el Ledger soberano.
- `ledger/`: Registro de claves públicas de nodos autorizados (Trust List Local).
