# 202037696_Grupo66 — Tarea 5

**Lenguajes Interpretados · UNAD · Escenarios 3 y 4**

Proyecto académico de simulación: integra los aportes de dos participantes de las tareas 2, 3 y 4 mediante un menú común de seis opciones. No hay comunicación física con dispositivos ni control real de maquinaria. Las reglas, registros y umbrales pertenecen a los ejercicios del curso, no constituyen especificaciones certificadas del fabricante.

## Estructura

| Archivo | Finalidad |
| --- | --- |
| `control_bombeo.py` | Tarea 2: control de nivel del tanque. |
| `diccionario_modbus.py` | Tarea 3: consulta por dirección o nombre. |
| `monitoreo_presion.py` | Tarea 4: versiones con copia y con `append()`. |
| `medir_rendimiento.py` | Medición de tiempo transcurrido y CPU del proceso. |
| `control_presion_gas.py` | Escenario 4: simulación de presión de gas natural. |
| `diccionario_sdm630.py` | Escenario 4: consulta de registros del analizador SDM630. |
| `main.py` | Menú integrado con seis opciones de funcionamiento. |
| `test_calidad.py` | Pruebas automatizadas con `unittest`. |
| `AUDITORIA_PEP8.md` | Fragmentos de los trabajos previos y cambios. |

## Ejecución

Requiere Python 3. No se necesitan paquetes externos para ejecutar el sistema ni sus pruebas unitarias. Para la auditoría de estilo, instalar `pycodestyle` con `python -m pip install pycodestyle`. Ejecutar desde la carpeta del proyecto:

```bash
python main.py
python -m unittest -v test_calidad
python -m pycodestyle --max-line-length=79 *.py
python medir_rendimiento.py
```

En Windows se puede usar `py` si `python` no está disponible. En Google Colab, cargar los ocho archivos `.py` en la misma carpeta y anteponer `!` a los comandos.

## Comportamiento y validación

- Bombeo: 0 o 100 % provoca falla; menos de 15 % suma 5; 15 a 85 % suma 2; mayor de 85 % (excepto 100) resta 4. Se conserva el máximo de muestras y el conteo de la muestra que detecta una falla. El caso histórico de 10 % y 20 muestras termina en 53 %.
- Modbus: direcciones 0x01, 0x03 y 0x09 con subclaves `unit`, `multiplier`, `modbus_type`, búsqueda por nombre normalizado y máximo de tres intentos.
- Presión: alerta alta solo por encima de 5.0 bar. Historial inicial de 15.000 lecturas. La versión optimizada modifica la lista existente; la original retorna una copia. Se conserva el contenido y la alerta, pero no la identidad de la lista.
- Presión de gas (escenario 4): simulación de hasta diez lecturas, con mensajes de respuesta y detención ante la condición crítica del ejercicio.
- SDM630 (escenario 4): consulta de las direcciones `0x00`, `0x06` y `0x46`, con un máximo de tres intentos.
- Integración: las entradas y mensajes de consola se separan de las funciones de cálculo. Se añade validación de entradas, y se pasa el historial explícitamente en vez de usar una variable global. Los módulos son simulaciones independientes accesibles desde un mismo menú; no se supone una relación física entre caudal, presión y nivel.

## Resultados de la Tarea 4 (PDF entregado)

Mediana de 200 ejecuciones con `time.perf_counter_ns()`, 15.000 lecturas y entrada de 5.6 bar: original 33.002 µs; optimizado 4.396 µs; reducción 86.68 %. Son tiempos transcurridos, no tiempo exclusivo de CPU ni porcentaje de uso de CPU.

## Resultados de la Tarea 5

Medición local anterior a la incorporación de los aportes del segundo participante, en Windows con Python 3.14.7, historial inicial de 15.000 lecturas y entrada de 5.6 bar. Las funciones adaptadas retornan los resultados en lugar de imprimirlos dentro del intervalo medido.

| Indicador | Original | Optimizado | Reducción |
| --- | ---: | ---: | ---: |
| Tiempo transcurrido | 23.350 µs | 0.500 µs | 97.86 % |
| Tiempo de CPU por operación | 34.332 µs | 0.186 µs | 99.46 % |

El tiempo transcurrido corresponde a la mediana de 200 ejecuciones con `time.perf_counter_ns()`. El tiempo de CPU por operación se estima mediante `time.process_time_ns()`, a partir de la mediana de cinco lotes por algoritmo: 8.192 operaciones por lote original y 2.097.152 por lote optimizado. Se incluye el costo del bucle, la liberación y la restauración del tamaño del historial. Los métodos no son directamente equivalentes y sus resultados dependen del entorno. No representan porcentajes de utilización de CPU ni deben atribuirse a la sesión histórica de Colab.

## Fuentes y alcance

- Tarea 2 — Primer Avance del Reto: Simulación de Lógica de Control, pp. 2–5.
- Tarea 3 — Mapeo de Datasheets a Diccionarios, pp. 3–8.
- Tarea 4 — Componente Práctico: Prácticas simuladas, pp. 2–7.
- PEP 8: https://peps.python.org/pep-0008/
- Python `time`: https://docs.python.org/3/library/time.html

## Validación del proyecto

En Windows con Python 3.14.7 se superaron las 10 pruebas automatizadas de calidad. La auditoría con `pycodestyle` detectó el incumplimiento E303 (exceso de líneas en blanco) en `test_calidad.py`; tras corregirlo, no se reportaron infracciones en los seis archivos Python revisados. También se verificó manualmente el menú integrado: bombeo (12 % inicial, 18 muestras y 51 % final), consulta Modbus 0x01 y alertas de presión para 4.8, 5.0 y 5.6 bar.

Después de incorporar los ocho aportes de `japrieto9-unad` a la rama principal, se amplió el menú con las opciones 5 (presión de gas) y 6 (SDM630). El 30 de noviembre de 2026 se repitió la auditoría con `pycodestyle` sobre los ocho archivos Python, sin infracciones reportadas, y se superaron las diez pruebas unitarias existentes en 0.006 s.

La verificación manual de la opción 5 mostró las cuatro respuestas previstas para las entradas simuladas 1.5, 3.0, 5.0 y 6.5 bar, incluida la detención en la última lectura. La opción 6 devolvió el registro `0x00`, fase L1, formato Float32 y umbral 250.0 definido en el diccionario académico. Ambos módulos regresaron al menú principal. Las diez pruebas unitarias existentes no cubren específicamente estos dos módulos nuevos.

Queda pendiente la coevaluación intergrupal y la consolidación del informe académico final.
