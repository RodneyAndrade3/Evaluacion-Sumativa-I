Enfoque DDD — Sistema de Reservas de Canchas Deportivas

¿Qué es Domain-Driven Design (DDD)?

DDD es un enfoque de diseño de software donde el dominio del negocio es el centro de todas las decisiones técnicas. El código habla el mismo idioma que el negocio (Ubiquitous Language) y las reglas de negocio viven dentro de los propios objetos de dominio.


```text
Estructura del proyecto
feature/ddd
│
├── domain/                              ← Núcleo del sistema 
│   ├── entities/
│   │   ├── cancha.py                   →  Entidad Cancha 
│   │   └── pago.py                     →  Entidad Pago
│   ├── value_objects/
│   │   ├── dinero.py                   →  Monto monetario inmutable con operaciones
│   │   └── horario_reserva.py          →  Rango horario con validación y solapamiento
│   ├── aggregates/
│   │   └── reserva_aggregate.py        →  Aggregate Root: ciclo de vida de Reserva
│   └── events/
│       └── reserva_events.py           →  ReservaCreada | ReservaCancelada | PagoRegistrado
│
├── application/
│   └── use_cases/
│       └── use_cases.py                →  AgregarCancha | CrearReserva | CancelarReserva | RegistrarPago
│
├── infrastructure/
│   └── repositories/
│       └── repositories.py             →  Repositorios en memoria
│
├── ui/
│   └── app.py                          →  Interfaz 
│
└── main.py                             ← Punto de entrada




Ventajas frente a las otras arquitecturas

| Característica                  | Espagueti | Por Capas | DDD |
|---------------------------------|-----------|-----------|  Si |
| Reglas de negocio en el dominio |    No     | Parcial   |  Sí |
| Value Objects tipados           |    No     |    No     |  Sí |
| Domain Events                   |    No     |    No     |  Sí |
| Ubiquitous Language             |    No     |  Parcial  |  Sí |
| Aggregate protege invariantes   |    No     |    No     |  Sí |
| Fácil de escalar/cambiar BD     |    No     |  Parcial  |  Solo cambia el repositorio |

```

Cómo ejecutar

Requisitos
 - Python 3.10 o superior

Ejecución
 - python main.py



