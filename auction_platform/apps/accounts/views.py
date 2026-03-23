import uuid
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import User
from .forms import RegistrationForm
from apps.payments.models import Wallet

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            # Generate token
            token = str(uuid.uuid4())
            user.email_verification_token = token
            user.save()

            # Send verification email
            verify_url = request.build_absolute_uri(f'/accounts/verify/{token}/')
            send_mail(
                'Verify your email',
                f'Click the link to verify your email: {verify_url}',
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
                fail_silently=False,
            )
            messages.success(request, 'Please check your email to verify your account.')
            return redirect('verification_sent')
    else:
        form = RegistrationForm()
    return render(request, 'registration/register.html', {'form': form})

def verify_email(request, token):
    user = get_object_or_404(User, email_verification_token=token)
    if not user.email_verified:
        user.email_verified = True
        user.is_active = True
        user.email_verification_token = ''
        user.save()
        # Create wallet for the user
        Wallet.objects.get_or_create(user=user)
        messages.success(request, 'Your email has been verified. You can now log in.')
    else:
        messages.info(request, 'Email already verified.')
    return redirect('login')

def verification_sent(request):
    return render(request, 'registration/verification_sent.html')