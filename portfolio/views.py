from django.shortcuts import render, redirect
from django.conf import settings
from django.core.mail import EmailMessage
from .models import ContactMessage

def home(request):
    error = ""
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()
        if name and "@" in email and message:
            ContactMessage.objects.create(name=name, email=email, subject=subject, message=message)
            if settings.CONTACT_EMAIL:
                EmailMessage(
                    subject=f"Portfolio contact: {subject or 'New message'}",
                    body=f"Name: {name}\nEmail: {email}\n\n{message}",
                    from_email=settings.DEFAULT_FROM_EMAIL or None,
                    to=[settings.CONTACT_EMAIL],
                    reply_to=[email],
                ).send(fail_silently=True)
            return redirect("/?sent=1#contact-me")
        error = "Please fill name, a valid email, and message."
    return render(request, "portfolio/home.html", {"sent": request.GET.get("sent"), "error": error})
