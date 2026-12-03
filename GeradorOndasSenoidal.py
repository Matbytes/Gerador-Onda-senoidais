#Gerador de ondas senoidais

#Bibliotecas
import numpy
import matplotlib
from matplotlib import pyplot
from matplotlib.ticker import MultipleLocator, FuncFormatter
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import math
from tkinter import *



def limpar():
    plotB.config(state=NORMAL)
    reB.destroy()
    graphCanvas.get_tk_widget().destroy()
 

def gerarGrafico():
    plotB.config(state=DISABLED)
    reB.place(x=350,y=200)

    amplVar = amplituFl.get()
    freqVar = freqFl.get()
    periodoVar = periodoFl.get()
    anguloVar = anguloFl.get()

    Ang = math.radians(anguloVar)
    Va = freqVar * math.pi * 2
    calculo = amplVar * math.sin(Va * periodoVar + Ang)
    
    y = numpy.arange(-2*math.pi, 2*math.pi, 0.01)
    x = amplVar * numpy.sin(freqVar * y + math.radians(anguloVar))

    graph = Figure(figsize=(4,3), dpi=100)

    ploTRO = graph.add_subplot(1, 1, 1)

    ploTRO.xaxis.set_major_locator(
        MultipleLocator(math.pi/2)
    )
    ploTRO.xaxis.set_major_formatter(
        FuncFormatter(lambda val, pos: f'{val/math.pi:g}π')
    )

    ploTRO.plot(y,x)

    global graphCanvas
    graphCanvas = FigureCanvasTkAgg(graph, master=root)
    graphCanvas.draw()

    graphCanvas.get_tk_widget().place(x=100,y=250)

    #Esse comando vai limpar a caixa de input
    amplituFl.set("0.0")
    freqFl.set("0.0")
    periodoFl.set("0.0")
    anguloFl.set("0.0")

#Parte da interface gráfica
#Configs básicas da janela
root = Tk()
root.title("Gerador de ondas senoidais")
root.geometry("600x600")

tOne = Label(root, text="Gerador de ondas senoidais", font=("Times New Roman", 14))
tOne.pack()

#Labels
ampL = Label(root, text="Amplitude: ")
freqL = Label(root, text="Frequência: ")
periodoL = Label(root, text="Período: ")
anguloL = Label(root, text="Ângulo de fase: ")

plotB = Button(root, text="Gerar gráfico", command=gerarGrafico)
reB = Button(root, text="Limpar", command=limpar)
plotB.place(x=230,y=200)

#Variaveis
amplituFl = DoubleVar()
freqFl = DoubleVar()
periodoFl = DoubleVar()
anguloFl = DoubleVar()

#Entries
ampE = Entry(root, textvariable=amplituFl)
freqE = Entry(root, textvariable=freqFl)
periodoE = Entry(root, textvariable=periodoFl)
anguloE = Entry(root, textvariable=anguloFl)

#Localização dos widgets
ampE.place(x=150, y=50)
freqE.place(x=150, y=80)
periodoE.place(x=150, y=110)
anguloE.place(x=150, y=140)

ampL.place(x=50, y=50)
freqL.place(x=50, y=80)
periodoL.place(x=50, y=110)
anguloL.place(x=50, y=140)

root.mainloop()