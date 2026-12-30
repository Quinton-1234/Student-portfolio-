import pathlib, re
p=pathlib.Path("portfolio/templates/portfolio/home.html")
t=p.read_text()
new="""<section><h2>06. Achievements and Certifications</h2>
<h3>Achievements</h3>
<p>As an Information Technology student, I have made progress in developing my technical knowledge and practical skills through academic learning and independent project development.</p>
<p>My key achievements include:</p>
<ol>
<li><b>Student Portal Development:</b> Successfully initiated and developed an individual university student portal project using Django, with the aim of improving academic information management and student services.</li>
<li><b>Web Development:</b> Gained practical experience in designing and developing web-based applications.</li>
<li><b>Database Management:</b> Developed foundational skills in database design and management using MySQL.</li>
<li><b>Problem-Solving:</b> Applied programming and analytical skills to identify and solve technical challenges.</li>
<li><b>Independent Project Development:</b> Demonstrated creativity, self-motivation, and the ability to work independently on IT projects.</li>
</ol>
<h3>Certifications and Professional Development</h3>
<p>I am currently working towards expanding my professional qualifications and technical competencies in Information Technology.</p>
<p>My areas of professional development include:</p>
<ul><li>Python Programming</li><li>Web Development</li><li>Database Management and MySQL</li><li>Artificial Intelligence</li><li>Cybersecurity Fundamentals</li><li>Computer Networking</li></ul>
<p><b>Certification Status:</b> Currently pursuing professional IT training and certifications.</p>
<p>I am committed to continuous learning, professional growth, and acquiring industry-recognised certifications that will strengthen my competence in the technology industry.</p>
</section>
"""
t2=re.sub(r"<section><h2>06\. Achievements and Certifications</h2>.*?</section>\n", new, t, flags=re.S)
assert t2!=t
p.write_text(t2)
print("achievements updated")
