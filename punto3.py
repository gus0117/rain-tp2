from nltk.corpus import stopwords 
from nltk.tokenize import word_tokenize
from nltk.stem import SnowballStemmer

file_path = "./texto1.txt"
text = open(file_path, encoding="utf-8").read().lower()
tokens = word_tokenize(text)
stop_words = set(stopwords.words('spanish'))

terminos = []
for termino in tokens: 
    if termino not in stop_words and termino.isalpha(): 
        terminos.append(termino)

stemmer = SnowballStemmer("spanish")   

print()
print("Termino".ljust(20), "Snowball".ljust(20))
print("_________________________________________")
print("")
for termino in terminos:
    print(termino.ljust(20), stemmer.stem(termino))