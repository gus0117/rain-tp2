from nltk import ngrams
from nltk.corpus import stopwords 
from nltk.tokenize import word_tokenize

file_path = "./texto1-parrafo1.txt"

text = open(file_path, encoding="utf-8").read().lower()
tokens = word_tokenize(text)
stop_words = set(stopwords.words('spanish'))

terminos = []
for termino in tokens: 
    if termino not in stop_words and termino.isalpha(): 
        terminos.append(termino)

# Function to generate n-grams from sentences.
def extract_ngrams(data, num):
    n_grams = ngrams(data, num)
    return [ ' '.join(grams) for grams in n_grams]

# Function to print n-grams.
def print_ngrams(terminos, n):
    n_grams = extract_ngrams(terminos, n)
    print(f"{n}-gramas:")
    for grams in n_grams:
        print(grams)

print_ngrams(terminos, 2)
print()
print_ngrams(terminos, 3)