# Modelo de Confianza Sin Trust List Externa (C2PA-CA Free)

Este módulo reemplaza la lista de certificados raíz X.509 convencionales por una verificación contra `ledger/nodos_confiables.json`. 
Un nodo valida la autenticidad de una trama LBH comprobando si la clave pública firmante existe en su libro local de nodos confiables.
