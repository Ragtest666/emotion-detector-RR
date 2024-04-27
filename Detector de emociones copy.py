import pyaudio
import wave
import tkinter as tk
from tkinter import messagebox

class AudioRecorder:
    def __init__(self):
        self.chunk = 1024  
        self.format = pyaudio.paInt16  
        self.channels = 1
        self.rate = 44100  
        self.frames = []
        self.is_recording = False

        self.root = tk.Tk()
        self.root.title("Grabador de Voz")

        self.start_button = tk.Button(self.root, text="Iniciar Grabación", command=self.start_recording)
        self.start_button.pack(pady=5)

        self.stop_button = tk.Button(self.root, text="Detener y Guardar", command=self.stop_and_save)
        self.stop_button.pack(pady=5)

        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.root.mainloop()

    def start_recording(self):
        self.is_recording = True
        self.frames = []
        self.audio = pyaudio.PyAudio()
        self.stream = self.audio.open(format=self.format, channels=self.channels,
                                      rate=self.rate, input=True,
                                      frames_per_buffer=self.chunk)
        print("Grabación iniciada...")

    def stop_and_save(self):
        if self.is_recording:
            self.is_recording = False
            self.stream.stop_stream()
            self.stream.close()
            self.audio.terminate()

            wf = wave.open("grabacion.wav", "wb")
            wf.setnchannels(self.channels)
            wf.setsampwidth(self.audio.get_sample_size(self.format))
            wf.setframerate(self.rate)
            wf.writeframes(b"".join(self.frames))
            wf.close()
            print("Grabación detenida y guardada como 'grabacion.wav'")
        else:
            messagebox.showwarning("Advertencia", "No hay grabación en curso")

    def close(self):
        if self.is_recording:
            messagebox.showwarning("Advertencia", "Por favor, detén la grabación antes de cerrar")
        else:
            self.root.destroy()

    def callback(self, in_data, frame_count, time_info, status):
        if self.is_recording:
            self.frames.append(in_data)
        return (in_data, pyaudio.paContinue)

if __name__ == "__main__":
    AudioRecorder()
