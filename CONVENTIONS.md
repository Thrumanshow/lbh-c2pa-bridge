# Reglas de Desarrollo

1. **Rutas e Interpretación:** Usar siempre rutas absolutas relativas a la raíz del repositorio o resolución dinámica con `pathlib.Path`.
2. **Entorno Móvil / Edge:** Optimizado para la ejecución en Termux (Python 3.10+) con dependencias nativas mínimas.
3. **Manejo de Archivos:** Usar construcciones `cat << 'EOF'` para la generación directa de archivos en terminal.
4. **Formato LBH:** Las tramas binarias producidas deben ser de longitud fija o empaquetadas mediante `struct` para optimizar almacenamiento y ancho de banda.
