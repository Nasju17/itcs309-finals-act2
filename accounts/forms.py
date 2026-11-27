from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.validators import UnicodeUsernameValidator
from django.core.exceptions import ValidationError


class RegisterForm(forms.Form):
    full_name = forms.CharField(
        label="Full Name",
        max_length=150,
        widget=forms.TextInput(attrs={"placeholder": "Your full name", "autocomplete": "name"}),
        error_messages={"required": "Please enter your full name."},
    )
    username = forms.CharField(
        label="Username",
        max_length=150,
        validators=[UnicodeUsernameValidator()],
        widget=forms.TextInput(attrs={"placeholder": "Choose a username", "autocomplete": "username"}),
        error_messages={"required": "Please choose a username."},
    )
    email = forms.EmailField(
        label="Email Address",
        widget=forms.EmailInput(attrs={"placeholder": "you@example.com", "autocomplete": "email"}),
        error_messages={
            "required": "Please enter your email address.",
            "invalid": "Please enter a valid email address.",
        },
    )
    password1 = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput(attrs={"placeholder": "Create a password", "autocomplete": "new-password"}),
        error_messages={"required": "Please create a password."},
    )
    password2 = forms.CharField(
        label="Confirm Password",
        strip=False,
        widget=forms.PasswordInput(attrs={"placeholder": "Re-enter your password", "autocomplete": "new-password"}),
        error_messages={"required": "Please confirm your password."},
    )
    terms = forms.BooleanField(
        required=True,
        error_messages={"required": "You must agree to the Terms and Conditions."},
    )

    def clean_username(self):
        username = self.cleaned_data["username"]
        if User.objects.filter(username__iexact=username).exists():
            raise ValidationError("This username is already taken.")
        return username

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("An account with this email already exists.")
        return email

    def clean(self):
        cleaned = super().clean()
        password1 = cleaned.get("password1")
        password2 = cleaned.get("password2")

        if password1:
            temp_user = User(
                username=cleaned.get("username", ""),
                email=cleaned.get("email", ""),
            )
            try:
                validate_password(password1, user=temp_user)
            except ValidationError as error:
                self.add_error("password1", error)

        if password1 and password2 and password1 != password2:
            self.add_error("password2", "Passwords do not match.")

        return cleaned

    def save(self):
        """Create the user. create_user() hashes the password for us."""
        data = self.cleaned_data
        name_parts = data["full_name"].split()
        return User.objects.create_user(
            username=data["username"],
            email=data["email"],
            password=data["password1"],
            first_name=name_parts[0],
            last_name=" ".join(name_parts[1:]),
        )


class LoginForm(AuthenticationForm):

    username = forms.CharField(
        label="Username or Email",
        max_length=254,
        widget=forms.TextInput(
            attrs={"placeholder": "Enter your username or email", "autocomplete": "username"}
        ),
        error_messages={"required": "Please enter your username or email."},
    )
    password = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput(
            attrs={"placeholder": "Enter your password", "autocomplete": "current-password"}
        ),
        error_messages={"required": "Please enter your password."},
    )
    remember_me = forms.BooleanField(required=False, label="Remember Me")

    error_messages = {
        "invalid_login": "Incorrect username/email or password. Please try again.",
        "inactive": "This account is inactive.",
    }

    def clean_username(self):
        """If the person typed an email, look up the matching username."""
        value = self.cleaned_data["username"].strip()
        if "@" in value:
            user = User.objects.filter(email__iexact=value).first()
            if user:
                return user.get_username()
        return value
