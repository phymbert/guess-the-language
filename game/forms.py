from django import forms


class CandidateForm(forms.Form):
    first_name = forms.CharField(max_length=80, label="First name")
    last_name = forms.CharField(max_length=80, label="Last name")
    email = forms.EmailField()


class AnswerForm(forms.Form):
    selected_language = forms.ChoiceField(widget=forms.RadioSelect)

    def __init__(self, *args, **kwargs):
        options = kwargs.pop("options", [])
        super().__init__(*args, **kwargs)
        self.fields["selected_language"].choices = [(opt, opt) for opt in options]
