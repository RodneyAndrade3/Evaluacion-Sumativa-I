Monolítico por Capas — Sistema de Reservas de Canchas

¿Qué es la Arquitectura Monolítica por Capas?
Es un metodo donde el sistema está dividido en capas con responsabilidades bien definidas, cada una comunicándose solo con la capa inmediatamente inferior. Aunque todo el código vive en un mismo proyecto, está organizado y separado.

Capas del proyect
```text
feature/capas
│
├── models/                  ← Capa de Modelos
│   ├── cancha.py            →  Clase Cancha
│   ├── reserva.py           →  Clase Reserva
│   └── pago.py              →  Clase Pago
│
├── repository/              ← Capa de Repositorio 
│   ├── cancha_repository.py →  CRUD de canchas en memoria
│   ├── reserva_repository.py→  CRUD de reservas en memoria
│   └── pago_repository.py   →  CRUD de pagos en memoria
│
├── services/                ← Capa de Servicios (lógica de negocio)
│   ├── cancha_service.py    →  Reglas para agregar/listar canchas
│   ├── reserva_service.py   →  Reglas para crear, cancelar y consultar reservas
│   └── pago_service.py      →  Reglas para registrar pagos y calcular vuelto
│
├── ui/                      ← Capa de Interfaz (presentación)
│   └── app.py               →  Interfaz 
│
└── main.py                  ← Punto de entrada de la aplicación

```

Flujo de comunicación entre capas

UI (app.py)
   ↓  llama a
Services (lógica de negocio + validaciones)
   ↓  llama a
Repository (almacenamiento en memoria)
   ↓  trabaja con
Models (objetos de datos)



Cómo ejecutar

Requisitos
 - Python 3.10 o superior


Ejecución
 - python main.py
