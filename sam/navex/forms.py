from django import forms
from .models import Appointment

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label="Your Name")
    email = forms.EmailField(label="Your Email")
    subject = forms.CharField(max_length=150, label="Subject")
    message = forms.CharField(widget=forms.Textarea, label="Message")


DEPARTMENT_CHOICES = [
('cardiology', 'Cardiology'),
('neurology', 'Neurology'),
('orthopedics', 'Orthopedics'),
('pediatrics', 'Pediatrics'),
]

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['name', 'email', 'phone', 'date', 'time', 'department', 'doctor', 'message']
        widgets = {
            'department': forms.Select(attrs={'id': 'id_department'}),
            'doctor': forms.Select(attrs={'id': 'id_doctor'}),
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
        }

