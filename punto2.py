from nltk.corpus import stopwords 
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from nltk.stem import LancasterStemmer

file_path = "./texto2.txt"

text = open(file_path, encoding="utf-8").read().lower()
tokens = word_tokenize(text)
stop_words = set(stopwords.words('english'))

terminos = []
for termino in tokens: 
    if termino not in stop_words and termino.isalpha(): 
        terminos.append(termino)

stemme_porter = PorterStemmer()
stemmer_lancaster = LancasterStemmer()

print("Termino".ljust(20), "Porter".ljust(20), "Lancaster")
print("_______________________________________________________")
print("")
for termino in terminos:
    print(termino.ljust(20), stemme_porter.stem(termino).ljust(20), stemmer_lancaster.stem(termino))
