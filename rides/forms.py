from django import forms
from .models import Ride

class RideRequestForm(forms.ModelForm):
    class Meta:
        model = Ride
        fields = ('origin_lat', 'origin_lng', 'dest_lat', 'dest_lng', 'origin_address', 'dest_address')
        widgets = {
            'origin_lat': forms.HiddenInput(),
            'origin_lng': forms.HiddenInput(),
            'dest_lat': forms.HiddenInput(),
            'dest_lng': forms.HiddenInput(),
            'origin_address': forms.TextInput(attrs={'placeholder': 'e.g., Avenue Habib Bourguiba, Tunis'}),
            'dest_address': forms.TextInput(attrs={'placeholder': 'e.g., La Marsa, Tunis'}),
        }
