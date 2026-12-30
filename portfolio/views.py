from django.shortcuts import render, redirect
from django.conf import settings
import json, urllib.request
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
            if settings.RESEND_API_KEY and settings.CONTACT_EMAIL:
                try:
                    req = urllib.request.Request(
                        'https://api.resend.com/emails',
                        data=json.dumps({
                            'from': 'Portfolio <onboarding@resend.dev>',
                            'to': [settings.CONTACT_EMAIL],
                            'reply_to': email,
                            'subject': f"Portfolio contact: {subject or 'New message'}",
                            'text': f"Name: {name}\nEmail: {email}\n\n{message}",
                        }).encode(),
                        headers={'Authorization': f"Bearer {settings.RESEND_API_KEY}", 'Content-Type': 'application/json'},
                    )
                    urllib.request.urlopen(req, timeout=10)
                except Exception:
                    pass
            return redirect("/?sent=1#contact-me")
        error = "Please fill name, a valid email, and message."
    return render(request, "portfolio/home.html", {"sent": request.GET.get("sent"), "error": error})
