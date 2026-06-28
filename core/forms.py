from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Student, IshBeruvchi, Texnikum, Kasb, AmaliyIsh

class StudentRegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=30)
    last_name = forms.CharField(max_length=30)
    texnikum = forms.ModelChoiceField(queryset=Texnikum.objects.all())
    kasb = forms.ModelChoiceField(queryset=Kasb.objects.all())
    kurs = forms.ChoiceField(choices=[(1,'1-kurs'),(2,'2-kurs'),(3,'3-kurs'),(4,'4-kurs')])
    tel_raqam = forms.CharField(max_length=20)
    
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
            Student.objects.create(
                user=user,
                texnikum=self.cleaned_data['texnikum'],
                kasb=self.cleaned_data['kasb'],
                kurs=self.cleaned_data['kurs'],
                tel_raqam=self.cleaned_data['tel_raqam']
            )
        return user

class EmployerRegistrationForm(UserCreationForm):
    kompaniya_nomi = forms.CharField(max_length=200)
    tel_raqam = forms.CharField(max_length=20)
    manzil = forms.CharField(widget=forms.Textarea)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()
            IshBeruvchi.objects.create(
                user=user,
                kompaniya_nomi=self.cleaned_data['kompaniya_nomi'],
                tel_raqam=self.cleaned_data['tel_raqam'],
                manzil=self.cleaned_data['manzil']
            )
        return user

class AmaliyIshForm(forms.ModelForm):
    class Meta:
        model = AmaliyIsh
        fields = ['nomi', 'tavsifi', 'rasm1', 'rasm2', 'rasm3', 'video_url']