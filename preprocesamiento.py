import re, nltk
from nltk.corpus import stopwords
from nltk.stem.snowball import SnowballStemmer

nltk.download("stopwords", quiet=True)
vacias = set(stopwords.words("spanish")) - {"no", "ni", "nunca"}
raiz = SnowballStemmer("spanish")

def preprocesar(textos):
  return textos.map(lambda s: " ".join(
    raiz.stem(t) for t in re.findall(r"\b\w+\b", str(s).lower())
    if t not in vacias))
