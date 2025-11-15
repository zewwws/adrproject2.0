# forms.py
from django import forms
from servizi.models import Professionista, Sede, Materia


class ProfessionistiFilterForm(forms.Form):
    sede = forms.ChoiceField(required=False, label=' Sede')
    materia = forms.ChoiceField(required=False, label=' Materia')
    presso_adr = forms.ChoiceField(choices=Professionista.MENU_CHOICES, required=False, label='Presso ADR')
    search = forms.CharField(required=False, label='Search by Name')

    def __init__(self, *args, **kwargs):
        sede_choices = kwargs.pop('sede_choices', None)
        materia_choices = kwargs.pop('materia_choices', None)

        super().__init__(*args, **kwargs)

        if sede_choices:
            self.fields['sede'].choices = [('', '-- Seleziona Sede --')] + [(sede.id, sede.title) for sede in sede_choices]

        if materia_choices:
            self.fields['materia'].choices = [('', '-- Seleziona Materia --')] + [(materia.id, materia.nome) for materia in materia_choices]

       