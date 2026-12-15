from django import forms
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from django.contrib.auth.password_validation import validate_password
from .models import User


class CustomUserCreationForm(forms.ModelForm):
    password1 = forms.CharField(label=_("Password"), widget=forms.PasswordInput)
    password2 = forms.CharField(label=_("Confirm Password"), widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('full_name', 'phone', 'email', 'role')

    def clean_password2(self):
        pw1 = self.cleaned_data.get("password1")
        pw2 = self.cleaned_data.get("password2")
        if pw1 and pw2 and pw1 != pw2:
            raise forms.ValidationError(_("Passwords don't match."))
        return pw2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user


class CustomUserChangeForm(forms.ModelForm):
    password = ReadOnlyPasswordHashField(label=_("Password"))

    class Meta:
        model = User
        fields = ('full_name', 'phone', 'email', 'password', 'role', 'is_active', 'is_admin')

    def clean_password(self):
        return self.initial["password"]


class RegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': _('Enter your password')
        }),
        label=_("Password")
    )

    class Meta:
        model = User
        fields = ['full_name', 'phone', 'password']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': _('Your full name')
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': _('Your phone number')
            }),
        }
        labels = {
            'full_name': _("Full Name"),
            'phone': _("Phone Number"),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['phone'].required = True

    def clean_password(self):
        password = self.cleaned_data['password']
        validate_password(password)
        return password


class ProfileUpdateForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(),
        required=False,
        label=_("Password")
    )

    class Meta:
        model = User
        fields = ['full_name', 'phone', 'email', 'password']
        widgets = {
            'phone': forms.TextInput(attrs={'placeholder': _('Phone number')}),
            'email': forms.EmailInput(attrs={'placeholder': _('Your email address')}),
        }
        labels = {
            'full_name': _("Full Name"),
            'phone': _("Phone Number"),
            'email': _("Email Address"),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.original_password = self.instance.password

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email:
            qs = User.objects.exclude(pk=self.instance.pk).filter(email=email)
            if qs.exists():
                raise forms.ValidationError(_("This email is already in use."))
        return email

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if phone:
            qs = User.objects.exclude(pk=self.instance.pk).filter(phone=phone)
            if qs.exists():
                raise forms.ValidationError(_("This phone number is already in use."))
        return phone

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if password:
            validate_password(password, self.instance)
        return password

    def clean(self):
        cleaned_data = super().clean()
        if not cleaned_data.get('phone') and not cleaned_data.get('email'):
            raise forms.ValidationError(_("Phone number or email is required"))
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        password = self.cleaned_data.get('password')
        if password:
            user.set_password(password)
        else:
            user.password = self.original_password
        if commit:
            user.save()
        return user
