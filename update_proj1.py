import pathlib, re
p=pathlib.Path("portfolio/templates/portfolio/home.html")
t=p.read_text()
new="""<section id="projects"><h2>05. Projects</h2>
<h3>PROJECT 01: RONGO UNIVERSITY STUDENT PORTAL</h3>
<p><b>Project Type:</b> Individual Web Development Project<br>
<b>Role:</b> Project Initiator and Sole Developer<br>
<b>Technologies:</b> Python, Django, MySQL, HTML, CSS and JavaScript<br>
<b>Development Environment:</b> Termux<br>
<b>Status:</b> In Development</p>
<p>The Rongo University Student Portal is a web-based information management system that I initiated and developed independently to improve the delivery of academic services and simplify interactions between students and university administration.</p>
<p>The system aims to provide a centralized platform where students can access academic services, submit requests, monitor application progress and communicate with university administrators.</p>
<details><summary><b>Read Full Project Details</b></summary>
<h4>Project Objectives</h4><ul><li>To digitize university academic services.</li><li>To simplify student administration and academic processes.</li><li>To improve communication between students and administrators.</li><li>To provide convenient access to student academic information.</li><li>To enhance efficiency, accountability and transparency in university operations.</li><li>To explore the integration of Artificial Intelligence into academic support services.</li></ul>
<h4>Student Portal</h4><ul><li>Student registration and authentication.</li><li>Student dashboard.</li><li>Academic requisition.</li><li>Student clearance.</li><li>Supervisor nomination.</li><li>Thesis management and progress tracking.</li><li>AI-powered academic assistance.</li></ul>
<h4>Administrator Portal</h4><ul><li>Administrative dashboard.</li><li>Student records management.</li><li>Academic requisition approval.</li><li>Clearance management.</li><li>Supervisor nomination management.</li><li>Thesis application monitoring.</li><li>Search students using registration numbers.</li><li>Bulk approval of eligible student requests.</li></ul>
<h4>Technologies and Tools Used</h4><ul><li>Python: Main programming language.</li><li>Django: Backend web development framework.</li><li>MySQL: Database management system.</li><li>HTML: Webpage structure.</li><li>CSS: User interface styling and responsiveness.</li><li>JavaScript: Interactive website functionality.</li><li>Termux: Mobile development environment.</li></ul>
<h4>My Role and Responsibilities</h4><p>As the sole developer, I independently undertook: identifying the problem and establishing the project concept, planning and designing the system architecture, developing the website structure and user interface, configuring the database, developing backend functionality, designing student and administrator dashboards, planning academic service workflows, working on system security and authentication, and testing and improving system functionality.</p>
<h4>Challenges Encountered</h4><p>During development, I encountered challenges involving database configuration, Django project setup, authentication implementation and system integration. I addressed these challenges through independent research, practical experimentation and continuous learning.</p>
<h4>Skills Acquired</h4><ul><li>Full-stack web development.</li><li>Database design and management.</li><li>Django framework development.</li><li>System analysis and design.</li><li>Problem-solving and troubleshooting.</li><li>Independent project management.</li><li>User interface design.</li></ul>
<h4>Project Outcome</h4><p>The project provides a foundation for a centralized university management platform. It demonstrates my ability to identify real-world problems, develop technical solutions and independently undertake software development projects.</p>
<h4>Future Improvements</h4><ul><li>Complete all system modules.</li><li>Integrate an AI academic chatbot.</li><li>Strengthen security and data protection.</li><li>Improve mobile and tablet responsiveness.</li><li>Conduct comprehensive system testing.</li><li>Deploy the system for online accessibility.</li></ul>
</details>
</section>
"""
t2=re.sub(r'<section id="projects">.*?</section>\n', new, t, flags=re.S)
assert t2!=t
p.write_text(t2)
print("project1 updated")
