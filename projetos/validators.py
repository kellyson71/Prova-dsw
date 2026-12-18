from django.core.exceptions import ValidationError


def validar_minimo_palavras(valor):
    total = len(valor.split())
    if total < 20:
        raise ValidationError(
            f"O resumo deve ter pelo menos 20 palavras (foram colocadas {total})"
        )


def validar_tamanho_arquivo(arquivo):
    if arquivo.size > 10 * 1024 * 1024:
        raise ValidationError("O arquivo deve ter no max 10 MB")
