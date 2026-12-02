import tkinter as tk

from controlador.controlador_juego import ControladorJuego


def main() -> None:
    ventana = tk.Tk()
    ventana.title("Dragon Ball: Torneo de Poder")
    ventana.configure(bg="#10152f")
    ventana.minsize(800, 600)
    ventana.geometry("800x600")
    ControladorJuego(ventana).iniciar()
    ventana.mainloop()


if __name__ == "__main__":
    main()
