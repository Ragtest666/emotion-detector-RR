`  `**UNIVERSIDAD DE GUADALAJARA**

**CENTRO UNIVERSITARIO DE LA COSTA**

![](imgs/Aspose.Words.261c497b-999d-4506-b4b1-1f887c777726.001.png)

**PROTOTIPO DE SELECCIÓN DE CANDIDATOS BASADO EN EL ANÁLISIS DE EMOCIONES CON INTELIGENCIA ARTIFICIAL PARA LA FUERZA DE VENTA EN LA EMPRESA REBECCA REALTORS**

Seminario de Solución de Problemas de Inteligencia Artificial II

**PRESENTA:**

209647392 – TESTELA CHÁVEZ JOSÉ MANUEL

**PROFESOR:**

Santo Rubio Pano

Puerto Vallarta, Jalisco a 14 de noviembre del 2023


# INDICÉ
[**Descripción de la Problemática**	4](#_toc150862569)

[**Justificación**	4](#_toc150862570)

[**Alcances del proyecto**	5](#_toc150862571)

[**Limitaciones**	6](#_toc150862572)

[**Objetivo General**	6](#_toc150862573)

[**Objetivos Específicos**	6](#_toc150862574)

[**Diagrama de Gantt**	7](#_toc150862575)

[**Metodología de Desarrollo (Metodología por Prototipo):**	8](#_toc150862576)

[Definición de Requisitos:	8](#_toc150862577)

[Diseño de Prototipo Inicial:	8](#_toc150862578)

[Desarrollo Rápido:	8](#_toc150862579)

[Pruebas Piloto:	8](#_toc150862580)

[Refinamiento y Mejora:	9](#_toc150862581)

[Evaluación Continua:	9](#_toc150862582)

[Entrega y Despliegue:	9](#_toc150862583)

[Documentación y Presentación:	9](#_toc150862584)

[**Metas**	9](#_toc150862585)

[**Materiales**	10](#_toc150862586)

[Hardware	10](#_toc150862587)

[Software	10](#_toc150862588)

[**Planificación del desarrollo**	11](#_toc150862589)

[**Solución Propuesta**	11](#_toc150862590)

[**Marco teórico**	12](#_toc150862591)

[**Conclusiones**	12](#_toc150862592)

[**Recomendaciones**	12](#_toc150862593)

[**Bibliografía**	13](#_toc150862594)






**INTRODUCCIÓN**

Para la materia de "Seminario de Solución de Problemas de Inteligencia Artificial 2", se presenta el siguiente proyecto, el cual aborda de manera innovadora la cuestión crítica de la selección de candidatos para la fuerza de ventas para la empresa "Rebecca Realtors". La esencia principal de este prototipo reside en la aplicación de avanzadas técnicas de análisis emocional durante las entrevistas con los aspirantes. Para lograr este objetivo, se recurre a las librerías OpenCV, deepface, mediapipe, Matplotlib y ReportLab, integrándolas en el entorno de programación Python. A través de este enfoque, se busca descubrir y evaluar las reacciones emocionales de los candidatos durante el transcurso de las entrevistas, presentando una herramienta altamente valiosa que tiene el potencial de mejorar de manera significativa el proceso de selección.

La librería Matplotlib desempeña un papel fundamental en este proyecto al permitir la generación de gráficas visuales. Estas gráficas, representarán de manera clara y visual las emociones experimentadas por cada entrevistado a lo largo del diálogo. La facilidad de interpretación de estas gráficas será esencial para reconocer patrones emocionales y variaciones que podrían ser cruciales para la toma de decisiones.

Por otro lado, se incorpora la librería ReportLab, la cual se utilizará para elaborar reportes que resuman en detalle los resultados del análisis de emociones para cada candidato. Estos reportes ofrecerán una visión integral de las emociones experimentadas durante la entrevista y proporcionarán a los evaluadores una base sólida para tomar decisiones fundamentadas. Los reportes generados a través de ReportLab estarán diseñados para ser claros, informativos y de fácil acceso, permitiendo a los evaluadores explorar y comprender las emociones de los candidatos de manera efectiva.

En resumen, este proyecto representa un avance en la integración de tecnologías de vanguardia en el proceso de selección de personal. La combinación de análisis emocionales respaldados por OpenCV, deepface y mediapipe, junto con la visualización y presentación de datos a través de Matplotlib y ReportLab, promete ofrecer una nueva vision en la evaluación de candidatos para la fuerza de ventas en "Rebecca Realtors". Aunque el proyecto presenta desafíos inherentes, como la precisión de detección y las limitaciones contextuales, se espera que su implementación traiga consigo un enfoque más informado y equitativo en la selección de candidatos, contribuyendo al éxito continuo de la empresa en el competitivo mercado inmobiliario.
# <a name="_toc150862569"></a>**Descripción de la Problemática**

La selección de candidatos para formar parte del equipo de ventas es un proceso crucial para asegurar el éxito de una empresa, especialmente en la industria inmobiliaria. Sin embargo, los métodos tradicionales de evaluación que se basan en habilidades y experiencia no siempre capturan la capacidad emocional y la adaptación cultural de los aspirantes. Reconocer a aquellos que pueden establecer relaciones efectivas con los clientes y manejar el estrés inherente a las ventas es esencial. Cabe destacar que, en el ámbito de las ventas, la transmisión de emociones desempeña un papel vital. La carencia de herramientas precisas y eficientes para evaluar estas cualidades emocionales puede dar lugar a contrataciones que no se ajustan, resultando en oportunidades perdidas y posiblemente afectando negativamente el rendimiento de la empresa.

# <a name="_toc150862570"></a>**Justificación**

La justificación para llevar a cabo este proyecto radica en la importancia crítica de comprender y evaluar las emociones transmitidas por los candidatos durante las entrevistas de selección, especialmente en el contexto de la fuerza de ventas. Las ventas no son simplemente transacciones comerciales, sino que implican la interacción humana y la construcción de relaciones. La capacidad de comunicar y percibir emociones adecuadamente es esencial para establecer conexiones efectivas con los clientes y para sobrellevar las demandas emocionales inherentes al proceso de ventas.

Las técnicas tradicionales de evaluación, que tienden a enfocarse en aspectos tangibles como habilidades técnicas y experiencia previa, a menudo no logran capturar la dimensión emocional y las competencias relacionadas. Es crucial identificar a los candidatos que pueden adaptarse emocionalmente a las diferentes situaciones, manejar la presión y establecer relaciones genuinas con los clientes.

En este sentido, el proyecto busca llenar un vacío importante al aplicar herramientas tecnológicas para analizar las expresiones faciales y gestos, y así revelar las emociones que los candidatos transmiten durante las entrevistas. Al abordar esta limitación en las técnicas convencionales de selección, se espera mejorar la precisión en la identificación de candidatos que demuestren aptitudes emocionales relevantes para el éxito en la fuerza de ventas.



# <a name="_toc150862571"></a>**Alcances del proyecto**

El proyecto se enfocará en varios aspectos clave:

- **Desarrollo del Prototipo:** El objetivo principal es crear un prototipo funcional que utilice las librerías OpenCV, deepface, mediapipe, Matplotlib y ReportLab en Python 3.7.2 Este prototipo permitirá analizar las expresiones faciales y gestos durante las entrevistas con candidatos.

- **Identificación de Emociones:** El prototipo se diseñará para detectar emociones como felicidad, tristeza, sorpresa y enojo, basándose en las expresiones faciales de los candidatos durante las entrevistas.


- **Generación de Gráficas:** Se utilizará la librería Matplotlib para generar gráficas que representen visualmente las variaciones emocionales de cada entrevistado a lo largo de la conversación. Estas gráficas serán herramientas visuales para identificar patrones y tendencias emocionales.

- **Generación de Reportes:** Se empleará la librería ReportLab para crear reportes detallados que resuman los resultados del análisis de emociones para cada candidato. Estos reportes proporcionarán una visión resumida de las emociones experimentadas y permitirán que los evaluadores tomen decisiones informadas.

El prototipo se centrará en mejorar la evaluación de los candidatos desde una perspectiva emocional, proporcionando información adicional a los métodos tradicionales de selección. Aunque habrá desafíos técnicos y limitaciones contextuales, se espera que este enfoque brinde una nueva capa de comprensión sobre las aptitudes emocionales de los candidatos y, en última instancia, contribuya a la optimización del proceso de selección de la fuerza de ventas en "Rebecca Realtors"









# <a name="_toc150862572"></a>**Limitaciones**
Se reconocen ciertas limitaciones que deben ser consideradas en este proyecto:

- **No almacena información en base de datos.**
- **No da retro alimentación con inteligencia artificial.**


Si bien estas limitaciones presentan desafíos significativos, el proyecto está diseñado para abordarlos de manera consciente y, a pesar de estas limitaciones, se espera que el análisis emocional resultante siga siendo valioso para mejorar la selección de candidatos para la fuerza de ventas en "Rebecca Realtors".
# <a name="_toc150862573"></a>**Objetivo General**

El objetivo general de este proyecto es desarrollar un PROTOTIPO DE SELECCIÓN DE CANDIDATOS BASADO EN EL ANÁLISIS DE EMOCIONES CON INTELIGENCIA ARTIFICIAL PARA LA FUERZA DE VENTA EN LA EMPRESA REBECCA REALTORS
# <a name="_toc150862574"></a>**Objetivos Específicos**

1. Investigar y seleccionar las técnicas de análisis de emociones más adecuadas que se integrarán en el prototipo. Este objetivo específico destaca la importancia de utilizar las técnicas más avanzadas en el análisis de emociones, lo que asegura la precisión y efectividad del sistema.
1. Diseñar y desarrollar una interfaz de usuario intuitiva y amigable que permita a los evaluadores de candidatos utilizar el sistema de manera efectiva. La usabilidad y la experiencia del usuario son fundamentales para el éxito del prototipo, y este objetivo se centra en garantizar que la interfaz sea fácil de usar.
1. Implementar algoritmos de IA para analizar las respuestas de los candidatos durante las entrevistas y evaluar sus habilidades emocionales. Este objetivo subraya la importancia de la implementación de algoritmos de IA para una evaluación precisa de las habilidades emocionales de los candidatos.
1. Validar el prototipo mediante pruebas piloto con candidatos reales y obtener retroalimentación para realizar mejoras. Las pruebas piloto son esenciales para medir la efectividad del prototipo en un entorno real y este objetivo destaca la importancia de la retroalimentación continua.
1. Evaluar el impacto del prototipo en la calidad de las contrataciones y en la eficiencia del proceso de selección de candidatos en Rebecca Realtors. Este objetivo demuestra la relevancia del proyecto al medir su impacto en términos de calidad y eficiencia en el proceso de selección.

# **Diagrama de Gantt**
![](imgs/Aspose.Words.261c497b-999d-4506-b4b1-1f887c777726.002.png)<a name="_toc150862575"></a>












# <a name="_toc150862576"></a>**Metodología de Desarrollo (Metodología por Prototipo):**

Para el desarrollo de este prototipo, se utilizará una metodología basada en el enfoque de prototipado. Este enfoque se caracteriza por la construcción rápida de versiones simplificadas del sistema para obtener retroalimentación temprana y refinar continuamente los requisitos y características del producto final. El proceso de desarrollo se dividirá en las siguientes fases:

## <a name="_toc150862577"></a>Definición de Requisitos:
- Identificación de las necesidades y objetivos de selección de candidatos en Rebecca Realtors.
- Reuniones con los interesados y expertos para comprender los requisitos emocionales específicos.
- Definición de los criterios de evaluación emocional y los indicadores clave de rendimiento (KPI).
## <a name="_toc150862578"></a>Diseño de Prototipo Inicial:
- Creación de un diseño de interfaz de usuario inicial que incluya las características principales del sistema.
- Selección de las técnicas de análisis de emociones y algoritmos de inteligencia artificial que se integrarán en el prototipo.
- Diseño de la arquitectura técnica del prototipo.

## <a name="_toc150862579"></a>Desarrollo Rápido:
- Implementación del prototipo con un enfoque en la construcción rápida y la funcionalidad básica.
- Integración de algoritmos de análisis de emociones y lógica de evaluación de candidatos.
- Desarrollo de una base de datos de prueba o integración con sistemas de gestión de candidatos existentes.

## <a name="_toc150862580"></a>Pruebas Piloto:
- Realización de pruebas piloto con candidatos reales y entrevistadores en Rebecca Realtors.
- Recopilación de datos de evaluación emocional y retroalimentación de los usuarios.
- Identificación de áreas de mejora y ajustes en el prototipo.

## <a name="_toc150862581"></a>Refinamiento y Mejora:
- Basándose en la retroalimentación de los usuarios y los resultados de las pruebas piloto, realizar mejoras en el prototipo.
- Ajuste de algoritmos de análisis de emociones para aumentar la precisión y la eficacia.
- Refinamiento de la interfaz de usuario para una mejor usabilidad.

## <a name="_toc150862582"></a>Evaluación Continua:
- Realización de evaluaciones periódicas para medir el impacto del prototipo en la calidad de las contrataciones y la eficiencia del proceso de selección.
- Identificación de métricas clave de rendimiento (KPI) para evaluar el éxito del prototipo.
- Aseguramiento de que el prototipo siga cumpliendo los objetivos establecidos.

## <a name="_toc150862583"></a>Entrega y Despliegue:
- Preparación del prototipo para su despliegue en un entorno de producción si se considera apropiado.
- Capacitación de los usuarios y el personal de recursos humanos en el uso del sistema.
- Establecimiento de un plan de mantenimiento y soporte para el prototipo en producción.

## <a name="_toc150862584"></a>Documentación y Presentación:
- Creación de documentación detallada que incluya manuales de usuario y técnicos.
- Preparación de una presentación para informar a los interesados y la alta dirección sobre el proyecto y sus resultados.

# <a name="_toc150862585"></a>**Metas**

- Implementar un prototipo funcional que demuestre la viabilidad de la tecnología de análisis de emociones en el proceso de selección de agentes de bienes raíces.
- Alcanzar una alta precisión en el análisis de emociones para identificar candidatos con habilidades emocionales deseables.
- Reducir significativamente el tiempo de selección y mejorar la calidad de las contrataciones, destacando la eficacia y eficiencia del prototipo.
- Dar opiniones de valor acerca del análisis realizado a los prospectos entrevistados.

# <a name="_toc150862586"></a>**Materiales**
## <a name="_toc150862587"></a>Hardware
- Computadora
  - Procesador de doble núcleo o superior de por lo menos 2GHz de velocidad.
  - 8 Gb de RAM mínimo
  - Almacenamiento SSD preferentemente para un rendimiento más rápido

- Dispositivo Capturador de imagen
  - Webcam de alta definición (720p mínimo) para capturar las expresiones faciales.
## <a name="_toc150862588"></a>Software
- Sistema operativo
  - Windows 10 o una distribución de Linux

- Lenguaje de Programación
  - Python 3.7.2

- Librerías necesarias
  - Opencv-python==4.6.0.66
  - Mediapipe==0.8.10.1
  - DeepFace==0.0.75
  - Tkinter
  - ReportLab
  - Matplotlib

- Herramientas de Control de Versiones
  - GitHub para gestionar el control de versiones del código



# <a name="_toc150862589"></a>**Planificación del desarrollo**

Mi plan es llevar a cabo todas las etapas de desarrollo del prototipo por mi cuenta de la mano del equipo de Rebecca Realtors quienes me compartirán de su experiencia en el ramo de las ventas. Esto implica investigar, diseñar, programar, crear la interfaz, implementar algoritmos, hacer pruebas exhaustivas y documentar todo el proceso. ¿Por qué? Porque quiero aprender y asumir el desafío. Creo que es una oportunidad para demostrar mis habilidades y conocimientos en la práctica. Estoy emocionado por este proyecto y espero aprender mucho de él

# <a name="_toc150862590"></a>**Solución Propuesta**

La solución propuesta consiste en un sistema de selección de candidatos basado en el análisis de emociones mediante inteligencia artificial. El prototipo se desarrolla con el objetivo de mejorar y optimizar el proceso de reclutamiento en la empresa Rebecca Realtors.

![](imgs/Aspose.Words.261c497b-999d-4506-b4b1-1f887c777726.003.png)![](imgs/Aspose.Words.261c497b-999d-4506-b4b1-1f887c777726.004.png) ![](imgs/Aspose.Words.261c497b-999d-4506-b4b1-1f887c777726.005.png) ![](imgs/Aspose.Words.261c497b-999d-4506-b4b1-1f887c777726.006.png)

![](imgs/Aspose.Words.261c497b-999d-4506-b4b1-1f887c777726.007.png)

# <a name="_toc150862591"></a>**Marco teórico**

La implementación del prototipo se basa en un conjunto de tecnologías que permiten la integración de la inteligencia artificial en el proceso de selección de candidatos. 



![](imgs/Aspose.Words.261c497b-999d-4506-b4b1-1f887c777726.008.png)







![](imgs/Aspose.Words.261c497b-999d-4506-b4b1-1f887c777726.009.png)![](imgs/Aspose.Words.261c497b-999d-4506-b4b1-1f887c777726.010.png)![](imgs/Aspose.Words.261c497b-999d-4506-b4b1-1f887c777726.011.png)





# <a name="_toc150862592"></a>**Conclusiones**

El proceso de desarrollo del prototipo ha revelado importantes conclusiones sobre la viabilidad y eficacia de la implementación de la inteligencia artificial en el proceso de selección de candidatos al igual que el utilizarla para el entrenamiento.

# <a name="_toc150862593"></a>**Recomendaciones**

Las recomendaciones para el prototipo de selección de candidatos basado en el análisis de emociones con inteligencia artificial podrían abordar varios aspectos:

1. La implementación de una base de datos.
1. Optimizar el código 
1. Desarrollar una interfaz más intuitiva y llamativa
1. Agregar medidas de seguridad

# <a name="_toc150862594"></a>**Bibliografía**

K., & K. (2022, December 29). Introduction to MediaPipe | LearnOpenCV. LearnOpenCV – Learn OpenCV, PyTorch, Keras, Tensorflow With Examples and Tutorials. <https://learnopencv.com/introduction-to-mediapipe/>

OpenCV: cv::VideoCapture Class Reference. (n.d.). <https://docs.opencv.org/3.4/d8/dfe/classcv_1_1VideoCapture.html>

matplotlib.pyplot.pie — Matplotlib 3.8.1 documentation. (n.d.). <https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.pie.html>

ReportLab Docs. (n.d.). <https://docs.reportlab.com/>

Rulicki, S., & Cherny, M. (2012, May 1). CNV comunicación no-verbal. Ediciones Granica S.A.
