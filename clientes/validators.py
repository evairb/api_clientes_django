import re
from validate_docbr import CPF


def cpf_valido(cpf):
    valida_cpf = CPF()
    return valida_cpf.validate(cpf)


def nome_valido(nome):
    return nome.isalpha()


def nome_curto(nome):
    return len(nome) < 3


def rg_valido(rg):
    return len(rg) == 9


def celular_valido(celular):
    """Valida se celular e valido (11 91234-1234)"""
    modelo = '[0-9]{2} [0-9]{5}-[0-9]{4}'
    resposta = re.findall(modelo, celular)
    return resposta
