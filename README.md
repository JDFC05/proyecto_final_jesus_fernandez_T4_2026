# 🎬 CineMax - Sistema de Reservas

Aplicación de terminal hecha en Python para reservar asientos en **CineMax**, un cine ficticio con 5 salas y una cartelera de 7 días.

Proyecto de práctica para aplicar listas, diccionarios, matrices, funciones, control de flujo y entrada de datos con `input()`.

## ✨ Funcionalidades

- **Ver cartelera de un día:** película, sala, horario y formato (Normal, 3D, 4DX, CXC).
- **Mostrar asientos:** mapa de la sala con filas (A-E) y columnas (1-6).
- **Reservar asiento:** valida que el asiento exista y esté libre, y guarda el nombre del cliente.
- **Cancelar reserva:** valida que el asiento esté ocupado antes de liberarlo.
- **Ver disponibilidad:** asientos libres, ocupados y porcentaje de ocupación de las 5 funciones de un día.

## 📋 Requisitos

- Python 3.6 o superior
- No necesita instalar librerías externas

## ▶️ Cómo ejecutarlo

1. Descarga o clona este proyecto.
2. Abre una terminal en la carpeta del proyecto.
3. Ejecuta:

```bash
python cinemax.py
```

> En algunos sistemas el comando es `python3 cinemax.py`.

## 🧭 Menú principal

```
===== CineMax - Sistema de Reservas =====
1. Ver cartelera de un día
2. Mostrar asientos de una función
3. Reservar asiento
4. Cancelar reserva
5. Ver disponibilidad
6. Salir
Seleccione una opción:
```

Los días y las funciones se eligen escribiendo el número que aparece en pantalla. Los asientos se escriben con letra y número, por ejemplo `C3`.

## 💺 Ejemplo de mapa de asientos

```
🎬 Resident Evil: Noche Cero | Sala 1 | 2:00 pm | Normal

        PANTALLA

    1  2  3  4  5  6
 A  X  .  .  .  .  .
 B  .  .  X  .  .  .
 C  .  .  .  .  .  .
 D  .  .  .  .  .  .
 E  .  .  .  .  .  .

.  = Libre     X = Ocupado
```

## 🗂️ Cómo está organizado

| Estructura | Para qué se usa |
| --- | --- |
| `cartelera` (diccionario) | Funciones de cada día: película, sala, horario y formato |
| `asientos` (diccionario de matrices) | Una matriz de 5x6 por función. Clave: `"Día-Sala"` |
| `reservas` (diccionario) | Nombre de quien reservó cada asiento. Clave: `"Día-Sala-Asiento"` |

Cada día, cada sala tiene una sola función, por eso `"Día-Sala"` identifica una función de forma única. Los asientos de un día no afectan a los de otro día.

## ⚠️ Limitaciones

- Las reservas se guardan solo en memoria: al cerrar el programa se pierden.
- Se reserva un asiento por vez.

## 👤 Autor

Jesus Fernandez