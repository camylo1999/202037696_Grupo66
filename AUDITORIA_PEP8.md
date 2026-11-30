# Auditoría de estilo e integración

Fragmentos de los ejercicios anteriores (no destinados a ejecutarse de forma independiente) y del proyecto integrado. La reparación de sintaxis, el diseño modular y la optimización son cambios distintos del estilo PEP 8.

## Tarea 2 — Bombeo

Antes (Tarea 2, p. 3, código reconstruido):

```python
elif nivel >= 15 and nivel <= 85:
    print("Control: Operación hidráulica normal")
    nivel += 2
```

Después (función `evaluar_nivel`):

```python
if 15 <= nivel <= 85:
    return nivel + 2, "Control: Operación hidráulica normal", True
```

Se conserva el intervalo inclusivo y la acción. La comparación encadenada es una simplificación legible, no una reparación obligatoria de PEP 8. Se separa cálculo de entrada/salida y se añaden validaciones de nivel y número de muestras.

## Tarea 3 — Modbus

Antes (Tarea 3, p. 7, fragmento de la búsqueda):

```python
def buscar_registro(consulta):
  entrada = normalizar_texto(consulta)
  datos = modbus_tuf.get(entrada)
  if datos is not None:
      return entrada, datos
```

Después (fragmento de `diccionario_modbus.py`):

```python
def buscar_registro(consulta):
    """Consultar por dirección hexadecimal o nombre de registro."""
    entrada = normalizar_texto(consulta)
    datos = modbus_tuf.get(entrada)
    if datos is not None:
        return entrada, datos
```

Se normaliza a cuatro espacios, se documenta el propósito y se conserva la búsqueda segura mediante `.get()`.

## Tarea 4 — Presión

Antes (Tarea 4, pp. 2 y 4; fragmento original):

```python
copia_memoria = historico_presion_bar.copy();
copia_memoria.append(lectura_actual)
if lectura_actual>5.0:print("Presion alta");historico_presion_bar=copia_memoria
else:print("Presion estable");historico_presion_bar=copia_memoria
```

Después (`verificar_presion_optimizada`, cuerpo de la función):

```python
historial.append(lectura_actual)
if lectura_actual > UMBRAL_PRESION_BAR:
    alerta = "Presion alta"
else:
    alerta = "Presion estable"
return historial, alerta
```

Se separan sentencias y se añaden espacios alrededor del operador. Se emplea una constante con nombre explícito y se elimina el estado global. La optimización de `copy()` a `append()` reduce el costo de O(n) a O(1) amortizado por inserción, no elimina el crecimiento del historial. El umbral sigue siendo 5.0 bar; no se implementan dos umbrales de histéresis.

## Criterios de revisión

Cuatro espacios de indentación, nombres `snake_case` para funciones y variables, constantes en mayúsculas, máximo 79 caracteres por línea en los archivos ejecutables, importaciones ordenadas y funciones documentadas. Ejecutar las pruebas en el entorno de entrega y registrar su resultado real.

## Registro de Auditoría PEP 8 (Revisión de Estilo)
- **Auditor PEP 8 asignado:** John Prieto
- **Estado de revisión del archivo:** En revisión iterativa módulo por módulo conforme a la guía de Tarea 5 indentación de 4 espacios, nombres `snake_case`, constantes en mayúsculas, máximo 79 caracteres por línea en archivos ejecutables, importaciones ordenadas y *docstrings*.
