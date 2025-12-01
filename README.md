# 🖥️ Simulador de Procesos con Hilos, Métricas del Sistema y Algoritmo de la Panadería (Bakery Algorithm)

---

## 📘 Descripción del Proyecto

> Este proyecto implementa un **simulador de procesos de un sistema operativo**, utilizando:

- **Hilos (threading)**
- **Bloques PCB simulados**
- **Control de concurrencia mediante el Algoritmo de la Panadería (Bakery Algorithm)**
- **Sección crítica exclusiva entre los procesos**
- **Interfaz gráfica con Tkinter**
- **Lectura de métricas reales del sistema (CPU, RAM, Disco) con `psutil`**
- **Estructura modular y orientada a objetos**

La aplicación funciona como un **Administrador de Tareas**, donde cada uno de los 
3 procesos simulados:

- **CPU**  
- **RAM**
- **Storage**

corre en un **hilo independiente**, solicita acceso a la **sección crítica**, 
obtiene permiso mediante el **Bakery Algorithm**, y muestra métricas actualizadas 
en tiempo real dentro de la interfaz gráfica.

El objetivo es **demostrar los principios de concurrencia**, sincronización de hilos 
y exclusión mutua **sin utilizar locks tradicionales**, mientras se visualiza el 
comportamiento en una interfaz moderna.

---

## 🎯 Objetivos de Aprendizaje

> Este proyecto fue diseñado para el curso de Sistemas Operativos, por lo que ilustra:

- 🧵 **Programación con hilos**
- 🔐 **Exclusión mutua sin primitivas del SO**
- 🍞 **Algoritmo Bakery de Lamport**
- ⚙️ **Simulación de estados de procesos**
- 📊 **Monitoreo de métricas del sistema**
- 🖼️ **Diseño de GUI para visualización de procesos concurrentes**
- 🧠 **Sección crítica compartida**
- 🏷️ **Estados de un proceso simulado**:  
  - `STOPPED`  
  - `REQUESTING`  
  - `IN-CS` (Sección Crítica)  
  - `WAITING`

---

## 🧩 Componentes del Sistema

### 🔸 1. **BakeryLock**

> Implementa el algoritmo de Lamport:

- Asignación de turnos basada en números crecientes
- Espera activa controlada
- Orden justo y determinista
- No requiere mutex del sistema operativo

### 🔸 2. **SharedState**

> Contiene:

- Estados de cada proceso
- Métricas producidas
- Acceso sincronizado

### 🔸 3. **SimulatedProcess**

> Cada proceso simula:

- Ejecución en un hilo independiente
- Solicitud al algoritmo Bakery
- Ingreso a sección crítica
- Obtención de métricas del sistema
- Salida de la sección crítica
- Estados actualizados constantemente

Puede correr con:

- Métricas reales usando `psutil`
- Métricas simuladas si `psutil` no está disponible

### 🔸 4. **TaskManagerGUI**

> Interfaz gráfica con:

- Botones Start/Stop por proceso  
- Panel de métricas independiente por proceso  
- Panel para visualizar el estado del Bakery Algorithm  
- Estética agradable compatible con pantallas pequeñas  
- Actualización automática cada 300 ms

---

## 🖼️ Características Principales

### ✔️ Tres procesos independientes:  

- CPU  
- RAM  
- Storage

### ✔️ Cada proceso:

- Se ejecuta en un hilo propio  
- Solicita entrada a sección crítica  
- La obtiene mediante Bakery Algorithm  
- Produce métricas dentro de la sección crítica  
- Las muestra en tiempo real  
- Puede detenerse manualmente  

### ✔️ Sección crítica protegida  

Solo **un proceso a la vez** puede producir métricas.

### ✔️ GUI moderna con Tkinter

- Estilo limpio  
- Tarjetas por proceso  
- Colores en estados  
- Diseño compacto para laptops de 11"  
- Distribución ajustada sin espacios desperdiciados  

---

## 🚀 Ejecución del Proyecto

### 📌 Requisitos

- Python **3.10 o superior**
- Tkinter (viene incluido en Windows y macOS)
- `psutil` (opcional, recomendado)

### 📦 Instalación

#### 1. Instalar dependencias (opcional):
```bash
pip install psutil
```

#### 2. Ejecutar el proyecto:
```bash
python3 src/main.py
```

---

## 🧠 Algoritmo de la Panadería (Bakery Algorithm)

> El algoritmo simula el turno que toman los clientes en una panadería:

- Cada proceso indica que está eligiendo número
- Obtiene un número mayor al máximo actual
- Espera a que los demás procesos:
- Terminen de elegir su número
- Tengan un número mayor, o
- Si es igual, posean un ID mayor
- Cuando cumple esas condiciones, entra a la sección crítica

> ✔️ Beneficios del Bakery Algorithm:

- No requiere locks del sistema operativo
- Evita condiciones de carrera
- Asegura orden justo y determinista
- Es correcto incluso en sistemas distribuidos
- Ideal para simulaciones educativas
- En este proyecto, se usa para garantizar que solo un proceso podrá generar 
métricas a la vez, en estricto orden de solicitud.

---

## 📊 GUI del Sistema

> La interfaz gráfica muestra:

### ➤ Panel izquierdo

Control de procesos (Start / Stop)

### ➤ Panel derecho

Métricas individualizadas para:

- CPU
- RAM
- Storage

### ➤ Panel inferior

Estado del Bakery Algorithm:

- STOPPED
- REQUESTING
- IN-CS
- WAITING

Colores intuitivos:

- 🟢 IN-CS
- 🟠 REQUESTING / WAITING
- 🔴 STOPPED

## 📚 Conceptos Aplicados

- Concurrencia con hilos
- Exclusión mutua sin semáforos
- Bakery Algorithm
- Simulación de procesos
- Estados del sistema operativo
- Sincronización entre múltiples hilos
- Arquitectura orientada a objetos
- Diseño gráfico con Tkinter

## 👨‍💻 Autor

**Cristian Camilo Cortes Ortiz**

Desarrollador de Software

202478542