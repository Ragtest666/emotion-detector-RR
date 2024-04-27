import flet as ft
import base64
import cv2
import matplotlib
import matplotlib.pyplot as plt
import numpy as np

#########################################Star Funcion Video Opencv#################################################


from flet.matplotlib_chart import MatplotlibChart

matplotlib.use("svg")

#cap = cv2.VideoCapture("C:\\Users\\parti\\Downloads\\traffichonkcarscare.mp4")
global cap 
cap = cv2.VideoCapture(0)
class Countdown(ft.UserControl):
    def __init__(self):
        super().__init__()
        self.is_running = True  # Indicador para controlar el bucle
        

    def did_mount(self):
        self.update_timer()

    def update_timer(self):
        while True:
            ret, frame = cap.read()
            if not ret:
                
                break

            _, im_arr = cv2.imencode('.png', frame)
            im_b64 = base64.b64encode(im_arr)
            self.img.src_base64 = im_b64.decode("utf-8")
            self.update()


    def build(self):
        self.img = ft.Image(
            border_radius=ft.border_radius.all(20),
            disabled=True
        )
        return self.img

def height_changed(e):
    print(e.control.value)

def main(page: ft.Page):
    page.title = "Detector de emociones"

    terminar_entrevista_btn = ft.OutlinedButton("Terminar Entrevista", icon="VIDEOCAM_OFF")
    terminar_entrevista_btn.on_click = lambda _: terminar_entrevista, (None)

    def terminar_entrevista(e):
        global cap
        
        if cap is not None:
            cap.release()
        cv2.destroyAllWindows
        

    terminar_entrevista_btn.on_click = terminar_entrevista    

    def limit_age_text(control, new_text):
        if len(new_text) > 3:
            control.value = new_text[:3]
            page.update()
        return new_text

    edad_field = ft.TextField(
        label="Edad",
        label_style=ft.TextStyle(color="#434343"),
        cursor_color=ft.colors.BLACK,
        border_color="#171717",
        color="#434343",
        text_size=15,
        on_change=lambda e: limit_age_text(edad_field, e.data),
        expand=True,  # Añadido expand=True
    )

    def limit_date_text(control, new_text):
        cleaned_text = ''.join([c for c in new_text if c.isdigit() or c == '/'])
        if len(cleaned_text) > 10:
            cleaned_text = cleaned_text[:10]
        if len(cleaned_text) > 2 and cleaned_text[2] != '/' and cleaned_text[:2].isdigit():
            cleaned_text = cleaned_text[:2] + '/' + cleaned_text[2:]
        if len(cleaned_text) > 5 and cleaned_text[5] != '/' and cleaned_text[3:5].isdigit():
            cleaned_text = cleaned_text[:5] + '/' + cleaned_text[5:]
        cleaned_text = cleaned_text.replace('//', '/')
        cleaned_text = cleaned_text.replace('///', '/')
        control.value = cleaned_text
        page.update()
        return new_text

    fecha_field = ft.TextField(
        label="Fecha de nacimiento",
        border_color="#171717",
        color="#434343",
        label_style=ft.TextStyle(color="#434343"),
        text_size=18,
        on_change=lambda e: limit_date_text(fecha_field, e.data),
        cursor_color=ft.colors.BLACK,
        cursor_width=2,
        expand=True,  # Añadido expand=True
    )

    # Crear un contenedor separado para los controles de captura de datos
    captura_datos_container = ft.Container(
        ft.Column(
            [
                ft.TextField(
                    border_color="#171717",
                    label="Nombre completo",
                    label_style=ft.TextStyle(color="#434343"),
                    cursor_color=ft.colors.BLACK,
                    color="#434343",
                    text_size=18,
                ),
                ft.Row(
                    [
                        edad_field,
                        ft.Dropdown(
                            label="Sexo",
                            border_color="#171717",
                            label_style=ft.TextStyle(color="#434343"),
                            text_size=15,
                            options=[
                                ft.dropdown.Option("Hombre"),
                                ft.dropdown.Option("Mujer")
                            ],
                            color="#434343",
                            bgcolor="RED",
                                expand=True,  # Añadido expand=True

                        ),
                        fecha_field
                    ],
                    spacing=20
                ),
                ft.TextField(
                    label="Antiguo trabajo",
                    label_style=ft.TextStyle(color="#434343"),
                    cursor_color=ft.colors.BLACK,
                    border_color="#171717",
                    color="#434343",
                    text_size=18,
                )
            ]
        ),
        border_radius=5,
        bgcolor="#dedede",
        padding=10,
        height=230,
        width=450,
         
    )

############################Star cierra la ventana##############################
    def close_window(e):
        page.window_destroy()
############################End cierra la ventana##############################

#########################################Star Editar boton#################################################
    button_style = ft.ButtonStyle(
    bgcolor="green",  # Establece el color de fondo
    color="white",  # Establece el color del texto y el icono
    )
#########################################Star Editar boton#################################################

    captura_datos_envolvente = ft.Container(
        content=captura_datos_container,
        alignment=ft.alignment.center,  # Alineación centrada inicialmente
        bgcolor="RED"

        
    )
    
    # Función para achicar el contenedor de captura de datos
    def achicar_captura_datos(e):
        captura_datos_envolvente.alignment = ft.alignment.top_right  # Alineación a la esquina superior derecha
        captura_datos_envolvente.padding = 10
        captura_datos_container.width=False
        captura_datos_container.height=False
        captura_datos_container.expand=True
        captura_datos_container.update()
        captura_datos_envolvente.update()


        # Fixing random state for reproducibility
    np.random.seed(19680801)

    dt = 0.01
    t = np.arange(0, 30, dt)
    nse1 = np.random.randn(len(t))  # white noise 1
    nse2 = np.random.randn(len(t))  # white noise 2

    # Two signals with a coherent part at 10Hz and a random part
    s1 = np.sin(2 * np.pi * 10 * t) + nse1
    s2 = np.sin(2 * np.pi * 10 * t) + nse2

    fig, axs = plt.subplots(2, 1)
    axs[0].plot(t, s1, t, s2)
    axs[0].set_xlim(0, 2)
    axs[0].set_xlabel("time")
    axs[0].set_ylabel("s1 and s2")
    axs[0].grid(True)

    cxy, f = axs[1].cohere(s1, s2, 256, 1.0 / dt)
    axs[1].set_ylabel("coherence")

    fig.tight_layout()

    hola= ft.Container(
                                expand=True,
                                bgcolor=ft.colors.BLUE,
                                content=ft.Column(
                                    controls=[
                                        MatplotlibChart(fig, expand=True),
                                    ],
                                    expand=True,
                                ),
                                visible=False
                    )


    ###############################################Star Crear un contenedor para el video de OpenCV############################################################
    video_container = ft.Container(
        content=ft.Container(
            margin=ft.margin.only(bottom=40),
            content=ft.Row(
                [
                    ft.Card(
                        elevation=30,
                        content=ft.Container(
                            bgcolor=ft.colors.WHITE24,
                            padding=10,
                            border_radius=ft.border_radius.all(20),
                            content=ft.Column(
                                [
                                    Countdown(),
                                    ft.Text("OPENCV WITH FLET", size=20, weight="bold", color=ft.colors.WHITE, ),
                                ]
                            ),
                        ),
                        
                    ),
                ],
            )
        ),
        visible=False,  # Inicialmente oculto
        
    )

    ContainerDatos=ft.Container(
            content=ft.Column(
            controls=
            [
            hola,
            ],
            
        ),
        disabled=True,
        visible=False,
        expand=True
    )
    
   

        # Asignar la función al botón "Iniciar Entrevista" (aún no definido)
    iniciar_entrevista_btn = ft.OutlinedButton("Iniciar Entrevista")
    iniciar_entrevista_btn.on_click = lambda _: achicar_captura_datos, (None)


        
###############################################End Crear un contenedor para el video de OpenCV############################################################

#########################################Star Funcion de hacer visible container Video#################################################
    def iniciar_entrevista(e):
        iniciar_entrevista_btn.visible = False  # Ocultar el botón "Iniciar Entrevista"
        video_container.visible = True
        video_container.disabled = False
        ContainerDatos.disabled=False
        ContainerDatos.visible=True
        hola.visible=True
        page.update()

    #Evento click  para que funcione el boton de "iniciar entrevista"
    iniciar_entrevista_btn.on_click = iniciar_entrevista 
#########################################End Funcion de hacer visible container Video#################################################


    page.add(
         ft.Row(
            [
                ft.Container(
                    alignment=ft.alignment.center,
                    content=ft.Column(
                        [
                            ft.Container(
                                expand=True,
                                content=ft.Column(
                                    controls=[
                                        iniciar_entrevista_btn,
                                        terminar_entrevista_btn,
                                        ft.OutlinedButton("Generar reporte", icon="DOCUMENT_SCANNER", style=button_style),
                                        ft.OutlinedButton("Historial", icon="HISTORY", style=button_style),
                                    ],
                                ),
                                padding=10,
                            ),
                            ft.Container(
                                content=ft.Row(
                                    [
                                        ft.OutlinedButton("SALIR", icon="OUTPUT", expand=True, style=button_style, on_click=close_window ),
                                    ],
                                ),
                                padding=10,
                            ),
                        ],
                    ),
                    width=180,
                    border_radius=5,
                    bgcolor="GREEN"
                ),

                ft.Container(
                    expand=True,
                    content=ft.Column(
                        [
                                    ft.Container(
                                        expand=True,
                                        
                                    content=ft.Row(
                                        [
                                            ft.Container(
                                                    expand=True,
                                                content=ft.Stack(
                                                    [
                                                        ft.Container(  # Contenedor de fondo
                                                        
                                                                expand=True,
                                                                border_radius=10,
                                                                padding=5,
                                                        ),
                                                         captura_datos_envolvente,  # Contenedor envolvente centrado inicialmente   
                                                     ],
                                                 ),
                                                 bgcolor="GREEN"
                                             ),
                                             ft.Container(
                                            content=ft.Container(
                                                margin=ft.margin.only(bottom=40),
                                                content=ft.Row(
                                                    [
                                                        video_container, 

                                                        
                                                    ],
                                                )
                                            ),
                                        ),
#########################################End VIDEO###########################                                        
                                        ],
                                     ),
                                 ),
#########################################Star Canvas########################### 
                                                          
                                                ContainerDatos,
                                        
                            ],
                         )                
                     ),
                
                ],
            expand=True
        )
    )

ft.app(target=main)