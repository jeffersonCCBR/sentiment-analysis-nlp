from src.previsao import prever

while True:
    frase = input("Digite um texto: ")
    print("Sentimento:", prever(frase))