import pathlib
# 1. Add portfolio to INSTALLED_APPS
p = pathlib.Path("portfolio_config/settings.py")
t = p.read_text()
if "'portfolio'" not in t:
    t = t.replace("'django.contrib.staticfiles',", "'django.contrib.staticfiles',\n    'portfolio',")
    p.write_text(t)

# 2. Create view
pathlib.Path("portfolio/views.py").write_text(
"from django.shortcuts import render\n\ndef home(request):\n    return render(request, 'portfolio/home.html')\n"
)

# 3. Create template
d = pathlib.Path("portfolio/templates/portfolio")
d.mkdir(parents=True, exist_ok=True)
(d / "home.html").write_text("""<!DOCTYPE html>
<html><head><title>My Portfolio</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>body{font-family:Arial;text-align:center;padding:40px;background:#111;color:white}h1{color:#00c853}.card{background:#222;padding:20px;border-radius:12px;margin:15px}</style>
</head><body>
<h1>My Portfolio</h1>
<p>BIT Student | Rongo University</p>
<p>Python | Django | MariaDB | HTML | CSS</p>
<div class="card"><h2>About Me</h2><p>I am an IT student building web projects with Django.</p></div>
<div class="card"><h2>Projects</h2><p>Student Portfolio System</p></div>
<div class="card"><h2>Contact</h2><p><a style="color:#00c853" href="/admin/">Admin Login</a></p></div>
</body></html>""")

# 4. Connect homepage url, keep admin
pathlib.Path("portfolio_config/urls.py").write_text(
"from django.contrib import admin\nfrom django.urls import path\nfrom portfolio import views\n\nurlpatterns = [\n    path('admin/', admin.site.urls),\n    path('', views.home, name='home'),\n]\n"
)
print("Portfolio created OK")
