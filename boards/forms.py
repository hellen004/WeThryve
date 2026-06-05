from django import forms
from .models import VisionBoard

class VisionBoardForm(forms.ModelForm):
    class Meta:
        model = VisionBoard
        fields = ['title', 'yearly_goal', 'monthly_goal', 'quote', 'image']