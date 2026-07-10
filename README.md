# The Architect’s Trial: Desacoplando el Destino 🏛️⚡

¡Bienvenido al **Proyecto Final - Misión 4**! Este repositorio contiene la implementación de un **Dashboard de Monitoreo de Criptomonedas** diseñado bajo un enfoque estrictamente desacoplado utilizando la arquitectura **MVVM (Model-View-ViewModel)** en Python y la librería gráfica **PySide6**.

El objetivo central de este proyecto es demostrar la madurez técnica de un desarrollador **Python Semi-Senior (SSR)** mediante la separación total de la lógica de negocio de la interfaz de usuario.

---

## 🏗️ Diagrama de la Arquitectura Final

El flujo de información y responsabilidades dentro de este sistema se rige bajo el siguiente esquema unidireccional y reactivo:



* **Modelo (The Core):** Contiene las reglas de negocio y los datos puros. Es 100% agnóstico a la presentación.
* **ViewModel (El Cerebro):** Actúa como mediador. Transforma los datos crudos del modelo en propiedades legibles para la interfaz y expone contratos reactivos (*Signals*).
* **Vista (La UI):** Una capa pasiva que solo se encarga de renderizar componentes visuales y enlazarse a los eventos/propiedades expuestos por el ViewModel.

---

## 🔬 Explicación Técnica: Data Binding Reactivo en Python

A diferencia de frameworks nativos en entornos como .NET (WPF/XAML), Python no cuenta con un motor de **Data Binding** bidireccional automático incorporado de forma nativa en sus tipados primitivos. Para resolver este desafío sin acoplar la vista, implementamos el **Patrón Observer** aprovechando el mecanismo avanzado de **Signals & Slots de PySide6 (Qt)**.

### ¿Cómo funciona el Binding implementado?

1. **Inyección de Dependencias Limpia:** El `CryptoViewModel` no instancia al modelo internamente. Lo recibe a través de su constructor (`__init__`), permitiendo que el modelo sea modificado o testeado de forma totalmente aislada.
   
2. **Propiedades Observables (*Signals*):** El ViewModel hereda de `QObject` y define contratos de salida utilizando `Signal`. Estas señales actúan como los canales de comunicación hacia el exterior:
   ```python
   price_changed = Signal(str)        # Envía el precio ya formateado en texto
   change_changed = Signal(str, bool) # Envía el porcentaje y el estado de tendencia
   is_loading = Signal(bool)          # Notifica estados de carga
   ```
3. Suscripción de la Vista (Slots): La vista (CryptoMainView) conecta sus widgets directamente a estas señales en el método setup_bindings(). Cuando el ViewModel emite un cambio mediante .emit(), la interfaz reacciona instantáneamente sin necesidad de que el programador altere manualmente el widget de la UI desde el modelo:
   ```python
   self.vm.price_changed.connect(self.lbl_price.setText)
   self.vm.is_loading.connect(lambda loading: self.btn_refresh.setEnabled(not loading))
   ```
## Estructura del repositorio
El código fuente se encuentra estrictamente dividido según las fronteras arquitectónicas del patrón:
   ```text
   ├── src/
   │   ├── model/         # Reglas de negocio y POPO (Plain Old Python Objects)
   │   ├── viewmodel/     # Capa de presentación, formateo y emisión de Signals
   │   └── view/          # Componentes visuales e inicialización de widgets de PySide6
   ├── tests/             # Suite de pruebas unitarias automatizadas con pytest
   ├── main.py            # Punto de entrada (Composición e Inyección de dependencias)
   └── requirements.txt   # Gestión de librerías externas
   ```
## Mantenibilidad y Suite de Pruebas
Una de las mayores ventajas de este desacoplamiento es la testabilidad. La lógica de presentación contenida en el ViewModel puede ser evaluada mediante pruebas unitarias automáticas sin necesidad de instanciar componentes de la GUI o levantar ventanas del sistema operativo.
Para ejecutar los tests automatizados y verificar la reactividad del contrato, utiliza el siguiente comando:
   ```bash
   pytest tests/
   ```
Para asegurar el cumplimiento estricto del tipado y aspirar al bonus "Type Safety Hero" (+50 XP), ejecuta la verificación estática:
   ```bash
   mypy src/
   ```