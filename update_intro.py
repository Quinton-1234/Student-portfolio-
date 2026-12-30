import pathlib
p = pathlib.Path("portfolio/templates/portfolio/home.html")
t = p.read_text()
old = "<p>Short introduction: I build web systems using Python, Django and MariaDB.</p>"
new = """<h2 style="color:white;border:none">Welcome to My IT Student Portfolio</h2>
<p>Welcome to my personal portfolio, a digital platform dedicated to showcasing my journey, skills, achievements, and development as an Information Technology student.</p>
<p>I am an enthusiastic and innovative IT student passionate about technology, software development, database management, networking, and emerging technological solutions.</p>
<p>This portfolio provides an overview of my academic background, technical competencies, practical projects, certifications, and professional interests. It also demonstrates my ability to apply theoretical knowledge to real-world challenges through technology.</p>
<p>My goal is to continuously develop my technical expertise, embrace innovation, solve problems, and contribute to the advancement of technology through creative and effective solutions.</p>
<p><b>Explore my portfolio and discover my journey in the world of Information Technology.</b></p>"""
t = t.replace(old, new)
p.write_text(t)
print("intro updated")
