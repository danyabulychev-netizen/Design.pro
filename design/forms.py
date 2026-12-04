import os
import re
from django import forms
from django.core.exceptions import ValidationError
from .models import CustomUser, Application

class RegistrationForm(forms.ModelForm):
    password = forms.CharField(label="Пароль", widget=forms.PasswordInput)
    password_confirm = forms.CharField(label="Повтор пароля", widget=forms.PasswordInput)
    personal_data_consent = forms.BooleanField(
        label="Согласие на обработку персональных данных",
        required=True,
        error_messages={'required': 'Необходимо дать согласие на обработку персональных данных.'}
    )

    class Meta:
        model = CustomUser
        fields = ['full_name', 'username', 'email', 'password', 'password_confirm', 'personal_data_consent']

    def clean_full_name(self):
        full_name = self.cleaned_data.get('full_name')
        if not re.match(r'^[А-Яа-яЁё\s-]+$', full_name):
            raise ValidationError("ФИО должно содержать только кириллические буквы, дефис и пробелы.")
        return full_name

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if not re.match(r'^[a-zA-Z-]+$', username):
            raise ValidationError("Логин должен содержать только латиницу и дефис.")
        if CustomUser.objects.filter(username=username).exists():
            raise ValidationError("Пользователь с таким логином уже существует.")
        return username

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        password_confirm = cleaned_data.get("password_confirm")

        if password and password_confirm and password != password_confirm:
            self.add_error('password_confirm', "Введенные пароли не совпадают.")
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['title', 'description', 'category', 'photo']

    def clean_photo(self):
        photo = self.cleaned_data.get('photo')
        if photo:
            ext = os.path.splitext(photo.name)[1].lower()
            valid_extensions = ['.jpg', '.jpeg', '.png', '.bmp']
            if ext not in valid_extensions:
                raise ValidationError("Допустимые форматы изображения: jpg, jpeg, png, bmp.")
            if photo.size > 2 * 1024 * 1024:
                raise ValidationError("Размер файла не должен превышать 2 МБ.")
        return photo
