import pathlib, re
p=pathlib.Path("portfolio/templates/portfolio/home.html")
t=p.read_text()
new="""<section><h2>04. Technical Skills</h2>
<h3>1. Programming</h3><ul><li>Python programming</li><li>Django framework</li><li>Basic Java programming</li><li>HTML and CSS</li></ul>
<h3>2. Web Development</h3><ul><li>Website design and development</li><li>Responsive web design</li><li>Front-end and back-end development</li><li>User interface design</li></ul>
<h3>3. Database Management</h3><ul><li>MySQL database management</li><li>MariaDB</li><li>Database creation and configuration</li><li>Data storage and retrieval</li></ul>
<h3>4. Computer Applications</h3><ul><li>Microsoft Word</li><li>Microsoft Excel</li><li>Microsoft PowerPoint</li><li>Computer troubleshooting</li></ul>
<h3>5. Networking and IT Support</h3><ul><li>Computer networking fundamentals</li><li>Network configuration basics</li><li>Hardware and software installation</li><li>Basic system maintenance</li></ul>
<h3>6. Development Tools</h3><ul><li>Visual Studio Code</li><li>Git and GitHub</li><li>Termux</li><li>Django development environment</li></ul>
</section>
"""
t2=re.sub(r"<section><h2>04\. Technical Skills</h2>.*?</section>\n", new, t, flags=re.S)
assert t2!=t
p.write_text(t2)
print("skills updated")
