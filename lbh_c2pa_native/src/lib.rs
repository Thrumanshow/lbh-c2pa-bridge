use pyo3::prelude::*;
use pyo3::exceptions::PyValueError;
use c2pa::Reader;
use std::io::Cursor;

/// Extrae el manifiesto C2PA especificando el tipo MIME (ej. "image/png", "image/jpeg")
#[pyfunction]
#[pyo3(signature = (data, format="image/jpeg"))]
fn read_manifest_from_bytes(data: &[u8], format: &str) -> PyResult<String> {
    let cursor = Cursor::new(data);
    let reader = Reader::from_stream(format, cursor)
        .map_err(|e| PyValueError::new_err(format!("Error leyendo C2PA: {}", e)))?;

    let json_manifest = reader.json();
    Ok(json_manifest)
}

/// Módulo Python exportado por PyO3 v0.23
#[pymodule]
fn lbh_c2pa_native(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(read_manifest_from_bytes, m)?)?;
    Ok(())
}
