from django import forms
from .models import TravelEntry


class TravelEntryForm(forms.ModelForm):
    class Meta:
        model = TravelEntry
        fields = [
            "title", "description", "date_start", "date_end", "photo",
            "location", "cost",
            "rating_mobility", "rating_safety", "rating_crowd", "rating_vegetation"
        ]
        widgets = {
            "date_start": forms.DateInput(attrs={"type": "date"}),
            "date_end": forms.DateInput(attrs={"type": "date"}),
            "rating_mobility": forms.NumberInput(attrs={"min": 1, "max": 5}),
            "rating_safety": forms.NumberInput(attrs={"min": 1, "max": 5}),
            "rating_crowd": forms.NumberInput(attrs={"min": 1, "max": 5}),
            "rating_vegetation": forms.NumberInput(attrs={"min": 1, "max": 5}),
        }
