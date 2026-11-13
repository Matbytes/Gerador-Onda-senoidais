#Gerador de ondas senoidais
import numpy
import matplotlib
from matplotlib import pyplot
from matplotlib.ticker import MultipleLocator, FuncFormatter
import math
from tkinter import *


print("\t Gerador de ondas senoidais")
Amplitu = float(input("\nDigite a amplitude da onda: "))
Periodo = float(input("\nDigite o periodo da onda: "))
Angulo = int(input("\nDigite o angulo de fase da onda: "))
FreqAn = float(input("\nDigite a frequencia da onda: "))

def gerarOndaSen():
    Ang = math.radians(Angulo)
    Va = FreqAn * math.pi * 2
    global calculo
    calculo = Amplitu * math.sin(Va * Periodo + Ang)
    #print("Valor: ", calculo)

def gráfico():
    y = numpy.arange(-2*math.pi, 2*math.pi, 0.01)
    x = Amplitu * numpy.sin(FreqAn * y + math.radians(Angulo))
    pyplot.figure(figsize=(8,4))
    pyplot.xlabel('x')
    pyplot.ylabel('f(t)')
   
    pyplot.gca().xaxis.set_major_locator(
        MultipleLocator(math.pi/2)
    )
    pyplot.gca().xaxis.set_major_formatter(
        FuncFormatter(lambda val, pos: f'{val/math.pi:g}π')
    )
    pyplot.plot(y, x)
    pyplot.show()

gerarOndaSen()
gráfico()