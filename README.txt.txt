DRAGON BALL: TORNEO DE PODER
Juego 2D de combate por turnos inspirado en Dragon Ball
Python + tkinter + arquitectura MVC + programación orientada a objetos

ENLACES
GitHub: https://github.com/weyzer34/dragon-ball-torneo-de-poder.git

DESCRIPCIÓN
El jugador elige a uno de tres guerreros inspirados en Dragon Ball:
- Goku (tipo Guerrero / Saiyajin): equilibrado. Usa Combo Saiyajin y Kamehameha.
  Su transformación es Super Saiyajin.
- Piccolo (tipo Místico / Namekiano): recupera energía rápidamente. Usa Golpe
  demoníaco y Makankosappo. Su transformación es Poder Desatado.
- Broly (tipo Coloso / Saiyajin legendario): tiene más vida. Usa Golpe
  devastador y Erupción de Ki. Su transformación es Super Saiyajin Legendario.

El rival se selecciona automáticamente. El combate funciona por turnos.
El jugador puede atacar, lanzar una técnica de energía, cargar Ki o transformarse.

CÓMO EJECUTAR
Requiere Python 3.10 o superior con tkinter. No usa librerías externas.
En la carpeta del proyecto ejecutar:
  python main.py

CONTROLES
Botones de la ventana o teclas:
1 = ataque físico
2 = técnica de energía
3 = cargar Ki
4 = transformación

ESTRUCTURA MVC (una clase por archivo)
modelo/       reglas y datos del juego
vista/        interfaz gráfica con tkinter
controlador/  casos de uso y entrada del usuario
interfaces/   contratos (clases abstractas)
patrones/     clases de los patrones de diseño
diagramas/    diagrama de casos de uso y diagrama de clases
main.py       punto de entrada

CASOS DE USO Y CONTROLADORES
1. Seleccionar guerrero -> ControladorSeleccion
2. Atacar             -> ControladorAtaque
3. Cargar Ki          -> ControladorEnergia
4. Transformarse      -> ControladorTransformacion
5. Consultar crónica  -> ControladorHistorial
Controladores de apoyo: ControladorAccion, ControladorJuego,
ControladorRival y ControladorEntrada.

CLASES DEL MODELO (10)
Luchador, Guerrero, Mistico, Coloso, Tecnica, TecnicaFisica,
TecnicaEnergia, Transformacion, Batalla e Historial.

CLASES ABSTRACTAS
- Luchador: base de Guerrero, Mistico y Coloso.
- Tecnica: base de TecnicaFisica y TecnicaEnergia.
- ControladorAccion: base de ControladorAtaque, ControladorEnergia
  y ControladorTransformacion.

INTERFACES
- IControlador: controladores con inicialización.
- IObservador: ControladorHistorial, ControladorJuego y Escena.
- IEstrategiaCombate: EstrategiaAgresiva y EstrategiaPrudente.
- IDibujable: Personaje, Arena y Efecto.

PATRONES DE DISEÑO
1. Strategy: el rival utiliza EstrategiaAgresiva o EstrategiaPrudente,
   elegida al azar en cada combate (ControladorRival).
2. Factory: FabricaLuchadores.crear(tipo) centraliza la creación de Goku,
   Piccolo y Broly mediante sus clases de luchador.
3. Observer: Sujeto notifica cada evento a ControladorHistorial,
   ControladorJuego y Escena.

INTERFAZ GRÁFICA
Tkinter: ventana, botones, barras de vida y Ki, arena espacial y efectos
visuales de combate.

DIAGRAMAS
La carpeta diagramas contiene el diagrama de casos de uso y el diagrama
de clases en formatos SVG y PNG.
