# Sistema de Préstamos de Equipos

Este proyecto es un sistema sencillo en Python para gestionar el préstamo y devolución de equipos, así como consultar su historial de uso. Permite registrar quién y cuándo realiza un préstamo, controlar la disponibilidad de los equipos y visualizar el historial de préstamos.

## Características

- **Ver equipos:** Muestra la lista de equipos y su estado (disponible o prestado).
- **Registrar préstamo:** Permite prestar un equipo disponible a un usuario, registrando la fecha y el nombre.
- **Registrar devolución:** Marca un equipo como disponible nuevamente.
- **Ver historial:** Muestra el historial de préstamos de cada equipo.

## Estructura del código

- `obtener_fecha_hoy()`: Devuelve la fecha actual en formato `YYYY-MM-DD`.
- `mostrar_equipos(equipos, solo_disponibles=False)`: Muestra los equipos y su disponibilidad.
- `registrar_prestamo(equipos)`: Registra el préstamo de un equipo disponible.
- `devolver_equipo(equipos)`: Registra la devolución de un equipo prestado.
- `ver_historial(equipos)`: Muestra el historial de préstamos de todos los equipos.
- `menu()`: Menú principal para interactuar con el sistema.

## Ejecución

Para ejecutar el sistema, abre una terminal y ejecuta:

```
python prestamos_equipos.py
```

## Requisitos

- Python 3.x

## Ejemplo de uso

Al iniciar el programa, verás un menú interactivo para seleccionar la acción deseada. Los equipos iniciales son:

- Portátil HP
- Proyector Epson
- Cámara Canon

Puedes agregar más equipos modificando el diccionario `equipos` en la función `menu()`.

## Autor

Desarrollado