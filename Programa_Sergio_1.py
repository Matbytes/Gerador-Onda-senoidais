import math
import numpy
import matplotlib
from matplotlib import pyplot

print(matplotlib.__version__)
#import matplotlib
#numpy.round(x , decimals = y) Aredonda uma array de numpy em até y casa após a vírgula

#Funções
def equaçãoUm(a, b, c, y, seno):
    #variaveis da função
    #a = 0.5
    #b = 2
    #c = math.pi
    #y = numpy.arange(-2*math.pi, 2*math.pi) #Comando que define o periodo da função, em Pi
    #print(y)
   # print("Fazendo calculo")
    seno = numpy.sin(y) #Define o seno dos periodos
    #print("Definindo seno")
    #Calculo
    
    resultado = a + (b/c) * seno #Variavel que calcula a função
    return resultado
    amplitude = (max(resultado) - min(resultado)) / 2
    periodo = math.pi * 2 / 1
    print("Amplitude: ",numpy.round(amplitude, decimals = 3))
    print("Periodo: ")
    #print(resultado, "\n")
    #grafico
    d = numpy.arange(-2*math.pi, 2 * math.pi, 0.01) #Define os valores do eixo Y
    f = 0.5 +  (2 / numpy.pi) * numpy.sin(d) #Define os valores do eixo X
    pyplot.figure(figsize=(8,4)) #Define o tamanho do grafico
    pyplot.plot(d,f, label="teste") #Comando que mostra as linhas do eixo X e Y
    pyplot.xlabel('x') #Nomeia o eixo X como 'x'
    pyplot.ylabel('f(x)') #Nomeia o eixo Y como 'f(x)'
    pyplot.grid(True) #Define que deve mostrar grade de auxilio (Optando entre false ou true)
    #pyplot.show() #Comando que abre o prompt para mostrar o grafico

def equaçãoDois(a, b, x, seno):
    #variaveis da função
    a = 2
    b = math.pi * 3
    x = numpy.arange(-2*math.pi, 2*math.pi) #Comando que define o periodo da função, em Pi
    #print(x)
    seno = numpy.sin(x * 3) #Define o seno dos periodos
    #Calculo
    calculo = (a/b) * seno  #Variavel que calcula a função
    print(calculo, "\n")
    return calculo
    #Grafico
    d = numpy.arange(-2*math.pi, 2 * math.pi, 0.01) #Define os valores do eixo Y
    f = (2/3 * math.pi) * numpy.sin(3*d)  #Define os valores do eixo X
    pyplot.figure(figsize=(8,4)) #Define o tamanho do grafico
    pyplot.plot(d,f) #Comando que mostra as linhas do eixo X e Y
    pyplot.grid(True) #Define que deve mostrar grade de auxilio (Optando entre false ou true)
    pyplot.show() #Comando que abre o prompt para mostrar o grafico


def equaçãoTres(a, b, z, seno):
    #variaveis da função
    a = 2
    b = math.pi * 5
    z = numpy.arange(-2 * math.pi, 2 * math.pi) #Comando que define o periodo da função, em Pi
    #print(z)
    seno = numpy.sin(z * 5) #Define o seno dos periodos
    #Calculo
    calculo2 = (a/b) * seno #Variavel que calcula a função
    print(calculo2, "\n")
    return calculo2
    #Grafico
    d = numpy.arange(-2*math.pi, 2 * math.pi, 0.01) #Define os valores do eixo Y
    f = (2/math.pi * 5) * numpy.sin(d * 5)  #Define os valores do eixo X
    pyplot.figure(figsize=(8,4)) #Define o tamanho do grafico
    pyplot.plot(d,f) #Comando que mostra as linhas do eixo X e Y
    pyplot.grid(True) #Define que deve mostrar grade de auxilio (Optando entre false ou true)
    pyplot.show() #Comando que abre o prompt para mostrar o grafico

def equaçãoQuatro(a, b, l, seno):
    #variaveis da função
    a = 2
    b = math.pi * 7
    l = numpy.arange(-2*math.pi, 2*math.pi) #Comando que define o periodo da função, em Pi
    print(l)
    seno = numpy.sin(l * 7) #Define o seno dos periodos
    #Calculo
    calculo3 = (a / b) * seno #Variavel que calcula a função
    print(calculo3 , "\n")
    return calculo3
    #grafico
    d = numpy.arange(-2*math.pi, 2 * math.pi, 0.01) #Define os valores do eixo Y
    f = (2/math.pi * 7) * numpy.sin(d * 7)  #Define os valores do eixo X
    pyplot.figure(figsize=(8,4)) #Define o tamanho do grafico
    pyplot.plot(d,f) #Comando que mostra as linhas do eixo X e Y
    pyplot.grid(True) #Define que deve mostrar grade de auxilio (Optando entre false ou true)
    pyplot.show() #Comando que abre o prompt para mostrar o grafico

def equaçãoCinco(a,b,k,seno):
     seno = numpy.sin(k * 9)
     calculo5 = (a / b) * seno
     return calculo5
    

def equaçãoSeis(a,b,j,seno):
    seno = numpy.sin(j * 11)
    calculo6 = (a / b) * seno
    return calculo6

def equaçãoSete(a,b,h,seno):
    seno = numpy.sin(h * 13)
    calculo7 = (a / b) * seno
    return calculo7

def equaçãoOito(a,b,g,seno):
    seno = numpy.sin(g * 15)
    calculo8 = (a / b) * seno
    return calculo8

def equaçãoNove(a,b,m,seno):
    seno = numpy.sin(m * 17)
    calculo9 = (a / b) * seno
    return calculo9

def equaçãoDez(a,b,n,seno):
    seno = numpy.sin(n * 19)
    calculo10 = (a / b) * seno
    return calculo10

def equaçãoOnze(a,b,v,seno):
    seno = numpy.sin(v * 21)
    calculo11 = (a / b) * seno
    return calculo11



def somaDeSeisTermos():
    valor11 = equaçãoOnze(2, math.pi * 21, numpy.arange(-2 * math.pi, 2*math.pi), numpy.sin(numpy.arange(-2 * math.pi, 2 * math.pi)))
    valor10 = equaçãoDez(2, math.pi * 19, numpy.arange(-2 * math.pi, 2 * math.pi), numpy.sin(numpy.arange(-2 * math.pi, 2 * math.pi)))
    valor9 = equaçãoNove(2, math.pi * 17, numpy.arange(-2 * math.pi, 2 * math.pi), numpy.sin(numpy.arange(-2 * math.pi, 2 * math.pi)))
    valor8 = equaçãoOito(2, math.pi * 15, numpy.arange(-2 * math.pi, 2 * math.pi), numpy.sin(numpy.arange(-2 * math.pi, 2 * math.pi)))
    valor7 = equaçãoSete(2, math.pi * 13, numpy.arange(-2 * math.pi, 2 * math.pi), numpy.sin(numpy.arange(-2 * math.pi, 2 * math.pi)))
    valor6 = equaçãoSeis(2, math.pi * 11, numpy.arange(-2 * math.pi, 2 * math.pi), numpy.sin(numpy.arange(-2 * math.pi, 2 * math.pi)))
    valor5 = equaçãoCinco(2, math.pi * 9, numpy.arange(-2 * math.pi, 2 * math.pi), numpy.sin(numpy.arange(-2 * math.pi, 2 * math.pi)))
    valor4 = equaçãoQuatro(2, math.pi * 7, numpy.arange(-2 * math.pi, 2 * math.pi), numpy.sin(numpy.arange(-2 * math.pi, 2 * math.pi)))
    valor3 = equaçãoTres(2, math.pi * 5, numpy.arange(-2 * math.pi, 2 * math.pi), numpy.sin(numpy.arange(-2 * math.pi, 2 * math.pi)))
    valor2 = equaçãoDois(2, math.pi * 3, numpy.arange(-2 * math.pi, 2 * math.pi), numpy.sin(numpy.arange(-2 * math.pi, 2 * math.pi)))
    valor1 = equaçãoUm(0.5, 2, math.pi, numpy.arange(-2*math.pi, 2*math.pi), numpy.sin(numpy.arange(-2*math.pi, 2*math.pi)))
    print(valor1 + valor2 + valor3 + valor4 + valor5 + valor6 + valor7 + valor8+ valor9 + valor10 + valor11)
    #Grafico
    x = numpy.arange(-2*math.pi, 2 * math.pi, 0.01)
    y = 0.5 + (2/math.pi) * numpy.sin(x) + (2/3 * math.pi) * numpy.sin(3 * x) + (2/ 5 * math.pi) * numpy.sin(5 * x) + (2/7 * math.pi) * numpy.sin(7 * x) + (2/9 * math.pi) * numpy.sin(9 * x) + (2/11 * math.pi) * numpy.sin(11 * x) + (2/13 * math.pi) * numpy.sin(13 * x) + (2/15 * math.pi) * numpy.sin(15 * x) + (2/17 * math.pi) * numpy.sin(17 * x) + (2/19 * math.pi) * numpy.sin(19 * x) + (2/21 * math.pi) * numpy.sin(21 * x)
    pyplot.figure(figsize=(32, 16))
    pyplot.plot(x, y)
    pyplot.grid(True)
    pyplot.show()


def diagramaEspectral():
    freqs = numpy.array([0, 1 , -1]) #Indica os valores das frequencias do sinal
    amps = numpy.array([ 2/(numpy.pi), 2/(numpy.pi) ])#Equivale os valores da intensidade de cada frequencia
    pyplot.stem(freqs, amps, basefmt=" ")
    pyplot.xlabel("Frequência")
    pyplot.ylabel("Amplitude")
    pyplot.title("Diagrama Espectral")
    pyplot.grid()
    pyplot.show() 


#Chamada de função
#equaçãoUm()
#equaçãoDois()
#equaçãoTres()
#equaçãoQuatro()
#somaDeSeisTermos()
diagramaEspectral()

#Temp
#0.5, 2/(numpy.pi), 2/(numpy.pi), 2/(3*numpy.pi), 2/(3*numpy.pi), 2/(5*numpy.pi), 2/(5*numpy.pi), 2/(7*numpy.pi),
#0, 1, -1, 3, -3,5, -5, 
#
#
#
#
