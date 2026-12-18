from django import forms

from .models import Integrante, Projeto


class ProjetoForm(forms.ModelForm):
    class Meta:
        model = Projeto
        fields = ["titulo", "resumo", "area", "orientador", "coorientador", "banner"]

    def clean_titulo(self):
        titulo = self.cleaned_data["titulo"]
        if titulo.isupper():
            raise forms.ValidationError("O título não pode ser escrito todo em letras maiúsculas.")
        return titulo


class BaseIntegrantesFormSet(forms.BaseInlineFormSet):
    default_error_messages = {
        **forms.BaseInlineFormSet.default_error_messages,
        "too_few_forms": "Nenhum integrante informado.",
    }


IntegrantesFormSet = forms.inlineformset_factory(
    Projeto,
    Integrante,
    formset=BaseIntegrantesFormSet,
    fields=["nome", "matricula"],
    extra=2,
    min_num=1,
    validate_min=True,
)
