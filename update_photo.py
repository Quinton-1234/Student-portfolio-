import pathlib
p=pathlib.Path("portfolio/templates/portfolio/home.html")
t=p.read_text()
if "load static" not in t:
    t="{% load static %}\n"+t
t=t.replace('<img alt="Profile Photograph">','<img src="{% static \'portfolio/profile.jpg\' %}" alt="Quinton Wafula">')
t=t.replace("header img{width:140px;height:140px;border-radius:50%;background:#ddd}","header img{width:160px;height:160px;border-radius:50%;object-fit:cover;border:4px solid #00a651}")
p.write_text(t)
print("photo updated")
