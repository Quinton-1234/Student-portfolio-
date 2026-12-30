import pathlib, re
p=pathlib.Path("portfolio/templates/portfolio/home.html")
t=p.read_text()
new="""<section><h2>07. Experience</h2>
<h3>IT Project Development Experience</h3>
<p><b>Independent IT Student Developer</b><br>2026 - Present</p>
<ul>
<li>Designed and developed a University Student Portal as an independent project.</li>
<li>Worked on planning and developing the portal using Django and MySQL.</li>
<li>Explored user authentication and secure login functionality.</li>
<li>Designed student and administrator dashboard interfaces.</li>
<li>Developed an understanding of database management and web application development.</li>
<li>Practised troubleshooting, debugging, and solving technical problems.</li>
<li>Improved my programming, system design, and project management skills through practical development.</li>
</ul>
</section>
"""
t2=re.sub(r"<section><h2>07\. Experience</h2>.*?</section>\n", new, t, flags=re.S)
assert t2!=t
p.write_text(t2)
print("experience updated")
