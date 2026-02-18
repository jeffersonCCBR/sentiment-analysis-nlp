import re
import unicodedata

def limpar_dados(texto):
    texto_sem_acentos = ''.join(
        c for c in unicodedata.normalize('NFKD', texto)
        if unicodedata.category(c) != 'Mn'
    )

    texto_limpo = texto_sem_acentos.lower()
    texto_limpo = re.sub(r'[^a-z\s]', '', texto_limpo)
    texto_limpo = re.sub(r'\s+', ' ', texto_limpo).strip()

    return texto_limpo