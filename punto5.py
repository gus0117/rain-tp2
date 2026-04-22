import nltk

# Se descarga el corpus brown para obtener el archivo cg58.

nltk.download('brown')

# Se obtiene el archivo cg58 del corpus brown.

files = nltk.corpus.brown.fileids()
ww = nltk.corpus.brown.words('cg58')

# Se detoqueniza el archivo cg58.

text = ' '.join(ww)
text = text.replace(" ,", ",").replace(" .", ".").replace(" !", "!").replace(" ?", "?")

# Se tokeniza en oraciones
sentences = nltk.sent_tokenize(text)

# Se muestra las primeras 10 oraciones tokenizadas.
print("Primeras 10 oraciones tokenizadas:")
for i in range(10):
    print(f"{i+1}. {sentences[i]}")
    