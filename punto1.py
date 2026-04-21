import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.probability import FreqDist
import matplotlib.pyplot as plt
import operator

#nltk.download('punkt_tab')
#nltk.download('punkt')
#nltk.download('stopwords')

file_path = "./texto1.txt"

text = open(file_path, encoding="utf-8").read().lower()
tokens = word_tokenize(text)
stop_words = set(stopwords.words('spanish'))

terminos = []
for termino in tokens: 
    if termino not in stop_words and termino.isalpha(): 
        terminos.append(termino)

frecuencias = {} 
for termino in terminos:
    cont = frecuencias.get(termino, 0)
    frecuencias[termino] = cont + 1

ordenado = sorted(frecuencias.items(), key=operator.itemgetter(1), reverse = True)
fdist = FreqDist(terminos)
fdist.plot(20, cumulative=False)

for elemento in ordenado:
    print (elemento)

plt.show()