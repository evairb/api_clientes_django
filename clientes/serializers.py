from rest_framework import serializers
from clientes.models import Cliente
from clientes import validators


class ClienteSerializer(serializers.ModelSerializer):
    """Exibindo todos os clientes"""
    class Meta:
        model = Cliente
        fields = '__all__'

    def validate(self, data):
        cpf = data.get('cpf', '')
        nome = data.get('nome', '')
        rg = data.get('rg', '')
        celular = data.get('celular', '')

        erros_globais = {}

        if not validators.cpf_valido(cpf):
            erros_globais['cpf'] = ["CPF Invalido"]

        if not validators.nome_valido(nome):
            erros_globais['nome'] = ["Digite apenas letras"]

        if validators.nome_curto(nome):
            erros_globais['nome'] = erros_globais.get('nome', []) + (
                ["Nome deve ter ao menos 3 letras"]
            )

        if not validators.rg_valido(rg):
            erros_globais['rg'] = ["RG Invalido"]

        if not validators.celular_valido(celular):
            erros_globais['celular'] = [
                'O numero de celular deve seguir este padrao: 11 91234-1234'
            ]
        if erros_globais:
            raise serializers.ValidationError(erros_globais)
        return data
