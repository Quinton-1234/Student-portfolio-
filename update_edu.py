import pathlib
p=pathlib.Path("portfolio/templates/portfolio/home.html")
t=p.read_text()
old="<section><h2>03. Education</h2><p><b>University:</b> Rongo University</p><p><b>Course:</b> Bachelor of Information Technology</p></section>"
new="""<section><h2>03. Education</h2>
<h3>Bachelor of Science in Information Technology (BIT)</h3>
<p><b>Rongo University</b><br>2026 - Present</p>
<p>Currently pursuing a degree in Information Technology, developing knowledge and practical skills in computer programming, database management, web development, networking, and information systems.</p>
<h4>Relevant Areas of Study</h4>
<ul>
<li>Introduction to Information Technology</li>
<li>Programming Fundamentals</li>
<li>Database Management Systems</li>
<li>Mathematics for IT</li>
<li>Computer Networks</li>
<li>Web Development</li>
<li>Operating Systems</li>
</ul>
</section>"""
assert old in t, "old not found"
p.write_text(t.replace(old,new))
print("education updated")
