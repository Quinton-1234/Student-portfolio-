import pathlib
p=pathlib.Path("portfolio/templates/portfolio/home.html")
t=p.read_text()
old="<section><h2>02. About Me</h2><p>Personal profile, academic background, career objectives, professional interests and biography to be added.</p></section>"
new="""<section><h2>02. About Me</h2>
<p>I am a passionate and dedicated Information Technology student at Rongo University with a strong interest in technology, software development, web design, database management, and artificial intelligence.</p>
<p>I am enthusiastic about learning new technologies, solving real-world problems, and developing innovative digital solutions that make work easier and more efficient.</p>
<p>I have a growing interest in web development using technologies such as Python, Django, HTML, CSS, JavaScript, and MySQL. I am also passionate about exploring how artificial intelligence can improve education, communication, and information management.</p>
<p>My goal is to become a skilled IT professional, continuously improve my technical abilities, and contribute to technological advancement through creativity, innovation, and teamwork.</p>
<p><i>"Learning today, innovating tomorrow, and building solutions for the future."</i></p>
</section>"""
assert old in t, "old not found"
p.write_text(t.replace(old,new))
print("about updated")
