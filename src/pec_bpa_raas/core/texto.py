"""Normalização de texto para os arquivos do DATASUS."""
import re
import unicodedata


def so_digitos(valor):
    """Só os dígitos de 0 a 9. Dígitos de outros alfabetos (como os de largura dupla) não passam: o arquivo é ASCII."""
    return re.sub(r"[^0-9]", "", str(valor if valor is not None else ""))


def e_numero(valor):
    """Verdadeiro só para texto feito de 0 a 9. str.isdigit() aceita "²", que int() recusa."""
    return bool(re.fullmatch(r"[0-9]+", str(valor if valor is not None else "")))


def sem_acento(valor):
    decomposto = unicodedata.normalize("NFKD", str(valor if valor is not None else ""))
    return "".join(c for c in decomposto if not unicodedata.combining(c))


def normaliza_texto(valor, maiusculas=True):
    """Remove acentos, troca o que não é ASCII imprimível por espaço e compacta espaços."""
    texto = re.sub(r"[^\x20-\x7E]", " ", sem_acento(valor))
    texto = re.sub(r" {2,}", " ", texto).strip()
    return texto.upper() if maiusculas else texto
