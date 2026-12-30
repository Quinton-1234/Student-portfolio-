import pathlib, re
p = pathlib.Path("portfolio_config/settings.py")
t = p.read_text()
new = """DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'student_portfolio',
        'USER': 'root',
        'PASSWORD': '1234',
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}"""
t = re.sub(r"DATABASES = \{.*?\n\}", new, t, flags=re.S)
p.write_text(t)
print("done")
