import pathlib, re
p=pathlib.Path("portfolio/templates/portfolio/home.html")
t=p.read_text()
new="""<section><h2>08. Contact Me</h2>
<p>I am always open to opportunities, collaborations, internships, and professional networking. Feel free to reach out to me through the following channels.</p>
<p><b>Name:</b> [Your Full Name]</p>
<p><b>Email:</b> [Your Professional Email Address]</p>
<p><b>Phone:</b> [Your Phone Number]</p>
<p><b>Location:</b> Kenya</p>
<p><b>GitHub:</b> [Your GitHub Profile Link]</p>
<p><b>LinkedIn:</b> [Your LinkedIn Profile Link]</p>
<p><b>Portfolio:</b> [Your Website URL]</p>
<h3>Get In Touch</h3>
<p>Have a project, opportunity, or question? I would be happy to hear from you. Let's connect and explore how technology can create meaningful solutions.</p>
</section>
"""
t2=re.sub(r"<section><h2>08\. Contact Me</h2>.*?</section>\n", new, t, flags=re.S)
assert t2!=t
p.write_text(t2)
print("contact updated")
