while True:
    try:
        from deepface import DeepFace
        import cv2
        import mediapipe as mp
        import tkinter as tk
        from tkinter import messagebox
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
        from reportlab.lib.styles import getSampleStyleSheet
        import matplotlib.pyplot as plt
        from matplotlib.gridspec import GridSpec
        from io import BytesIO
        evolucion=0
        contador=0
        list_x=[]
        list_y=[]
        emocionPositiva=0
        emocionNegativa=0
        enojado=0
        disgustado=0
        miedoso=0
        feliz=0
        triste=0
        sorprendido=0
        neutral=0
        def aumentar_feliz():
            global feliz
            global contador
            global evolucion
            evolucion+=1
            contador+=1
            feliz+=1
            list_x.append(contador)
            list_y.append(evolucion)
        def obtener_sumafeliz():
            return feliz
        def aumentar_enojo():
            global enojado
            global contador
            global evolucion
            evolucion-=1
            contador+=1
            enojado+=1
            list_x.append(contador)
            list_y.append(evolucion)
        def obtener_sumaEnojo():
            return enojado
        def aumentar_disgusto():
            global disgustado
            global contador
            global evolucion
            evolucion-=1
            contador+=1
            disgustado+=1
            list_x.append(contador)
            list_y.append(evolucion)
        def obtener_disgusto():
            return  disgustado
        def aumentar_miedo():
            global miedoso
            global contador
            global evolucion
            evolucion-=1
            contador+=1
            miedoso+=1
            list_x.append(contador)
            list_y.append(evolucion)
        def obtner_miedo():
            return miedoso
        def aumentar_tristeza():
            global triste
            global contador
            global evolucion
            evolucion-=1
            contador+=1
            triste+=1
            list_x.append(contador)
            list_y.append(evolucion)
        def obtener_tristeza():
            return triste
        def aumentar_sorpresa():
            global sorprendido
            global contador
            global evolucion
            evolucion+=1
            contador+=1
            sorprendido+=1
            list_x.append(contador)
            list_y.append(evolucion)
        def obtener_sorpresa():
            return sorprendido
        def aumentar_neutro():
            global neutral
            global contador
            global evolucion
            evolucion=evolucion
            contador+=1
            neutral+=1
            list_x.append(contador)
            list_y.append(evolucion)
        def obtener_neutro():
            return neutral

        def aumentar_emocionPositiva():
            global emocionPositiva
            emocionPositiva += 1
        def obtener_sumaPositiva():
            return emocionPositiva
        def aumentar_emocionNegativa():
            global emocionNegativa
            emocionNegativa += 1
        def obtener_sumaNegativa():
            return emocionNegativa
        
        def reporte():
            nombre=nombre_entry.get()
            anos=edad_entry.get()
            sex=sexo_entry.get()
            trabajo=antiguo_trabajo_entry.get()
            naci=fecha_nacimiento_entry.get()
            porcentajePos=(emocionPositiva/(emocionPositiva+emocionNegativa))*100
            porcentajeNeg=(emocionNegativa/(emocionPositiva+emocionNegativa))*100
            sentimientos={'Positivos':(porcentajePos),'Negativos':(porcentajeNeg)}
            x = ['Enojo', 'Disgusto', 'Miedo', 'Tristeza', 'Sorpresa', 'Neutro', 'Feliz']
            y = [enojado, disgustado, miedoso, triste, sorprendido, neutral, feliz]
            sentiPos={ 'Sorpresa':sorprendido, 'Neutro':neutral, 'Feliz':feliz}
            sentiNeg={'Enojo':enojado, 'Disgusto':disgustado, 'Miedo':miedoso, 'Tristeza':triste}
            pdf_buffer = BytesIO()
            pdf = SimpleDocTemplate(pdf_buffer, pagesize=letter)

            # Estilos para el PDF
            styles = getSampleStyleSheet()
            titulo_style = styles['Title']

            # Agregar título al PDF
            pdf_title = Paragraph("Entrevista a " + str(nombre), titulo_style)
            pdf.build([pdf_title])
            parrafo_style = styles['BodyText']

            # Crear gráficos con Matplotlib
            fig = plt.figure(figsize=(10, 12))  # Ajusta el tamaño de la figura aquí
            gs = GridSpec(3, 1, height_ratios=[4, 4, 4], hspace=0.5)

            # Gráfico de pastel
            axs0 = fig.add_subplot(gs[0])
            axs0.pie(sentimientos.values(), labels=sentimientos.keys(), autopct='%1.1f%%', startangle=90, colors=['lightcoral', 'lightskyblue'])
            axs0.set_title('Distribución de Sentimientos')

            # Gráfico de barras
            axs1 = fig.add_subplot(gs[1])
            axs1.bar(x, y, color='teal')
            axs1.set_title('Veces que se mostró cada sentimiento')
            axs1.set_xlabel('Sentimientos')
            axs1.set_ylabel('Veces Mostrado')

            # Grafico Subplot
            axs2 = fig.add_subplot(gs[2])
            axs2.set_title('Desenvolvimiento en entrevista')
            axs2.plot(list_x, list_y)

            # Guardar gráficos en BytesIO
            img_buffer = BytesIO()
            plt.savefig(img_buffer, format='png')
            img_buffer.seek(0)

            # Crear un objeto de imagen para ReportLab
            pdf_img = Image(img_buffer, width=500, height=400)

            # Agregar gráficos al PDF
            
            
            emocion_positiva_menos_frecuente = max(sentiPos, key=sentiPos.get)
            emocion_negativa_mas_frecuente=max(sentiNeg, key=sentiNeg.get)

            # Consejo general
            consejo_general = f"El candidato {nombre}, nacido el {naci} con la edad de {anos} años, quien anteriormente se desempeñaba como {trabajo} "
            consejos_adicionales = {
                'Enojo': 'Cultiva la empatía para comprender mejor las perspectivas de los demás y mantener la calma en situaciones desafiantes.',
                'Disgusto': 'Fomenta la tolerancia y la aceptación para abordar las situaciones difíciles con una actitud más positiva.',
                'Fuego': 'Enfrenta tus miedos gradualmente, estableciendo metas alcanzables para superarlos y mantener la serenidad en momentos difíciles.',
                'Tristeza': 'Aprende a ver la tristeza como una oportunidad para crecer y fortalecerte emocionalmente, manteniendo una actitud constructiva.',
                'Sorpresa': 'Adopta una mentalidad de aceptación y adaptabilidad frente a las sorpresas inesperadas, respondiendo de manera reflexiva.',
                'Neutro': 'Experimenta con expresiones emocionales para conectar más profundamente con los demás en diversas situaciones.',
                'Feliz': 'Comparte tu alegría con los demás y cultiva un sentido de gratitud para mantener un equilibrio emocional en cualquier circunstancia.'
            }
            # Determinar si es apto o no
            if porcentajePos >= 60 and porcentajeNeg <= 40:
                consejo_general += "es apto como asesor inmobiliario pues mostro un "+str(round(porcentajePos,1))+"%"+" de emociones positivas"
                consejo_especifico = f" Debes mejorar en la expresión de la emoción {emocion_negativa_mas_frecuente}. "
                consejo_general +=consejo_especifico
            else: 
                consejo_general += "no es apto como asesor inmobiliario "+str(round(porcentajeNeg,1))+"%"+" de emociones negativas"
                consejo_especifico = f" Debes mejorar en la expresión de la emoción {emocion_positiva_menos_frecuente}. "
                consejo_general += consejo_especifico
           
            

            pdf_consejos=Paragraph(consejo_general, parrafo_style)
            pdf.build([pdf_title, Spacer(1, 12), pdf_img,pdf_consejos])

            # Obtener el PDF como bytes
            pdf_buffer.seek(0)
            pdf_bytes = pdf_buffer.getvalue()

            # Guardar el PDF en un archivo
            with open(f'reporte_entrevista {nombre}.pdf', 'wb') as f:
                f.write(pdf_bytes)


            print("Emocion Negativa: "+str(emocionNegativa)+" \nEmociones Positivas: "+str(emocionPositiva))

        def deteccion ():
            nombre=nombre_entry.get()
            anos=edad_entry.get()
            sex=sexo_entry.get()
            trabajo=antiguo_trabajo_entry.get()
            naci=fecha_nacimiento_entry.get()
            
            if nombre:
                if anos:
                    if sex:
                        if trabajo:
                            if naci:
                                detros = mp.solutions.face_detection
                                rostros = detros.FaceDetection(min_detection_confidence= 1, model_selection=0.8)
                                dibujorostro = mp.solutions.drawing_utils
                                cap = cv2.VideoCapture(0)

                                # Empezamos
                                while True:
                                    # Leemos los fotogramas
                                    ret, frame = cap.read()
                                    # Leemos imagen
                                    img =cv2.imread("img.png")
                                    img = cv2.resize(img, dsize=(128,100))
                                    ani, ali, c = img.shape

                                    # Correccion de color
                                    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

                                    # Procesamos
                                    resrostros = rostros.process(rgb)

                                    # Deteccion
                                    if resrostros.detections is not None:
                                        # Registramos
                                        for rostro in resrostros.detections:
                                            # Extraemos informacion de ubicacion
                                            al, an, c = frame.shape
                                            box = rostro.location_data.relative_bounding_box
                                            xi, yi, w, h = int(box.xmin * an), int(box.ymin * al), int(box.width * an), int(box.height * al)
                                            xf, yf = xi + w, yi + h

                                            # Dibujamos
                                            cv2.rectangle(frame, (xi, yi), (xf, yf), (255, 255, 0), 1)
                                            frame[10:ani + 10, 10:ali+10] = img

                                            # Informacion
                                            info = DeepFace.analyze(rgb, actions=['age', 'gender', 'race', 'emotion'], enforce_detection= False)

                                            # Edad
                                            edad = str(info['age'])

                                            # Emociones
                                            emociones = info['dominant_emotion']

                                            # Race
                                            race = info['dominant_race']

                                            # Genero
                                            gen = info['gender']
                                            print(str(gen) + " de " + str(edad) + " años de edad, con estado de animo " + str(emociones) + " de etnia " + str(race))

                                            # Traducimos
                                            if gen == 'Man':
                                                gen = 'Hombre'

                                                # Emociones
                                                if emociones == 'angry':
                                                    emociones = 'enojado'
                                                    aumentar_emocionNegativa()
                                                    aumentar_enojo()
                                                if emociones == 'disgust':
                                                    emociones = 'disgustado'
                                                    aumentar_emocionNegativa()
                                                    aumentar_disgusto()
                                                if emociones == 'fear':
                                                    emociones = 'miedoso'
                                                    aumentar_emocionNegativa()
                                                    aumentar_miedo()
                                                if emociones == 'happy':
                                                    emociones = 'feliz'
                                                    aumentar_emocionPositiva()
                                                    aumentar_feliz()
                                                if emociones == 'sad':
                                                    emociones = 'triste'
                                                    aumentar_emocionNegativa()
                                                    aumentar_tristeza()
                                                if emociones == 'surprise':
                                                    emociones = 'sorprendido'
                                                    aumentar_emocionPositiva()
                                                    aumentar_tristeza()
                                                if emociones == 'neutral':
                                                    emociones = 'neutral'
                                                    aumentar_neutro()

                                                # Race
                                                if race == 'asian':
                                                    race = 'asiatico'
                                                if race == 'indian':
                                                    race = 'indio'
                                                if race == 'black':
                                                    race = 'negro'
                                                if race == 'white':
                                                    race = 'blanco'
                                                if race == 'middle eastern':
                                                    race = 'oriente medio'
                                                if race == 'latino hispanic':
                                                    race = 'latino'

                                            elif gen == 'Woman':
                                                gen = 'Mujer'

                                                # Emociones
                                                if emociones == 'angry':
                                                    emociones = 'enojada'
                                                if emociones == 'disgust':
                                                    emociones = 'disgustada'
                                                if emociones == 'fear':
                                                    emociones = 'miedosa'
                                                if emociones == 'happy':
                                                    emociones = 'feliz'
                                                if emociones == 'sad':
                                                    emociones = 'triste'
                                                if emociones == 'surprise':
                                                    emociones = 'sorprendida'
                                                if emociones == 'neutral':
                                                    emociones = 'neutral'

                                                # Race
                                                if race == 'asian':
                                                    race = 'asiatica'
                                                if race == 'indian':
                                                    race = 'india'
                                                if race == 'black':
                                                    race = 'negra'
                                                if race == 'white':
                                                    race = 'blanca'
                                                if race == 'middle eastern':
                                                    race = 'oriente medio'
                                                if race == 'latino hispanic':
                                                    race = 'latina'

                                            # Mostramos info
                                            cv2.putText(frame, str(gen), (65, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
                                            cv2.putText(frame, str(emociones), (75, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
                                            cv2.putText(frame, str(race), (75, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
                                            

                                    # Mostramos los fotogramas
                                    cv2.imshow("Entrevista", frame)

                                    # Leemos el teclado
                                    t = cv2.waitKey(5)
                                    if t == 27:
                                        break
                                cv2.destroyAllWindows()
                                cap.release()
                            else:
                                messagebox.showinfo("Error","No tienes que dejar ni un espacio en blanco")
                        else:
                            messagebox.showinfo("Error","No tienes que dejar ni un espacio en blanco")
                    else:
                        messagebox.showinfo("Error","No tienes que dejar ni un espacio en blanco")
                else:
                     messagebox.showinfo("Error","No tienes que dejar ni un espacio en blanco")
            else:
                 messagebox.showinfo("Error","No tienes que dejar ni un espacio en blanco")         
            
            
        # Crear ventana principal
        ventana = tk.Tk()
        ventana.title("Aplicación de Entrevista")

        # Crear y configurar el frame
        frame = tk.Frame(ventana, padx=20, pady=20)
        frame.pack()

        # Etiquetas y campos de texto
        nombre_label = tk.Label(frame, text="Nombre completo:")
        nombre_label.grid(row=0, column=0, sticky="w")
        nombre_entry = tk.Entry(frame)
        nombre_entry.grid(row=0, column=1)

        edad_label = tk.Label(frame, text="Edad:")
        edad_label.grid(row=1, column=0, sticky="w")
        edad_entry = tk.Entry(frame)
        edad_entry.grid(row=1, column=1)

        fecha_nacimiento_label = tk.Label(frame, text="Fecha de nacimiento:")
        fecha_nacimiento_label.grid(row=2, column=0, sticky="w")
        fecha_nacimiento_entry = tk.Entry(frame)
        fecha_nacimiento_entry.grid(row=2, column=1)

        sexo_label = tk.Label(frame, text="Sexo:")
        sexo_label.grid(row=3, column=0, sticky="w")
        sexo_entry = tk.Entry(frame)
        sexo_entry.grid(row=3, column=1)

        antiguo_trabajo_label = tk.Label(frame, text="Antiguo trabajo:")
        antiguo_trabajo_label.grid(row=4, column=0, sticky="w")
        antiguo_trabajo_entry = tk.Entry(frame)
        antiguo_trabajo_entry.grid(row=4, column=1)

        # Botones
        entrevistar_button = tk.Button(frame, text="Entrevistar", command=deteccion)
        entrevistar_button.grid(row=5, column=0, padx=10, pady=10)

        reporte_button = tk.Button(frame, text="Generar Reporte", command=reporte)
        reporte_button.grid(row=5, column=1, padx=10, pady=10)

        # Iniciar la aplicación
        ventana.mainloop()
        break
    except ImportError:
        exec("pip install opencv-python==4.6.0.66")
        print(exec)
        exec("pip install mediapipe==0.8.10.1")
        print(exec)
        exec("pip install deepface==0.0.75")
        print(exec)