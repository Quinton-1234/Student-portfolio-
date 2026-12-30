import textwrap

raw = [
("T","QUINTON WAFULA"),
("S","Information Technology Student"),
("C","Email: qwintonwafula@gmail.com | Phone: 0141337345 | Location: Kenya"),
("",""),
("H","PROFESSIONAL PROFILE"),
("N","A motivated and innovative Information Technology student at Rongo University with a strong interest in software development, web development, database management and artificial intelligence. Passionate about designing and developing technology-based solutions to solve real-world problems. Demonstrates independent project development skills, creativity, problem-solving abilities and a commitment to continuous learning."),
("",""),
("H","EDUCATION"),
("B","Rongo University"),
("N","Bachelor of Information Technology - Present"),
("",""),
("H","TECHNICAL SKILLS"),
("L","Python Programming"),("L","Django Web Development"),("L","HTML and CSS"),
("L","MySQL Database Management"),("L","Responsive Web Design"),("L","Database Design"),
("L","Software Development"),("L","Problem Solving and Debugging"),
("",""),
("H","PROJECTS"),
("B","Rongo University Student Portal"),
("L","Independently initiated and developed a university student portal project."),
("L","Designed the portal to support digital academic processes."),
("L","Explored Django and MySQL for backend development and database management."),
("L","Planned student and administrator dashboards."),
("L","Incorporated the concept of AI-powered academic assistance."),
("L","Focused on improving university administrative efficiency and student services."),
("",""),
("H","WORK EXPERIENCE"),
("B","Independent Software Development Projects"),
("L","Practical experience in developing web-based applications."),
("L","Experience in project planning, system design and database configuration."),
("L","Independent problem-solving and technical implementation."),
("",""),
("H","ACHIEVEMENTS"),
("L","Development of an independent university student portal project."),
("L","Development of a personal portfolio website using Django."),
("",""),
("H","PERSONAL SKILLS"),
("L","Creativity and innovation"),("L","Critical thinking"),("L","Communication skills"),
("L","Time management"),("L","Independent learning"),("L","Teamwork and collaboration"),
("L","Adaptability"),
("",""),
("H","CAREER OBJECTIVE"),
("N","To develop my knowledge and practical experience in Information Technology while contributing innovative technological solutions to organisations and society."),
("",""),
("H","REFEREES"),
("N","Available upon request."),
]

items=[]
for kind,text in raw:
    if kind=="":
        items.append((kind,""))
    elif kind=="L":
        for i,part in enumerate(textwrap.wrap(text,88)):
            items.append((kind, ("- "+part) if i==0 else "  "+part))
    elif kind=="N":
        for part in textwrap.wrap(text,92):
            items.append((kind,part))
    else:
        items.append((kind,text))

pages=[[]]
y=815
for kind,text in items:
    h={"T":24,"S":18,"C":16,"H":19,"B":15,"":7}.get(kind,12.5)
    if y-h<30:
        pages.append([]); y=815
    pages[-1].append((kind,text,y)); y-=h

def esc(s):
    return s.replace("\\","\\\\").replace("(","\\(").replace(")","\\)")

streams=[]
for page in pages:
    c=[]
    for kind,text,y in page:
        if not text: continue
        if kind=="T": font,size,color,x="F2",20,"0 0.4 0.25",170
        elif kind=="S": font,size,color,x="F2",13,"0 0 0",190
        elif kind=="C": font,size,color,x="F1",9,"0 0 0",105
        elif kind=="H": font,size,color,x="F2",12,"0 0.4 0.25",42
        elif kind=="B": font,size,color,x="F2",11,"0 0 0",42
        elif kind=="L": font,size,color,x="F1",11,"0 0 0",58
        else: font,size,color,x="F1",11,"0 0 0",42
        c.append(f"BT /{font} {size} Tf {color} rg {x} {y} Td ({esc(text)}) Tj ET")
    streams.append("\n".join(c).encode())

objects=[]
objects.append(b"<< /Type /Catalog /Pages 2 0 R >>")
kids=" ".join(f"{5+i*2} 0 R" for i in range(len(streams)))
objects.append(f"<< /Type /Pages /Kids [{kids}] /Count {len(streams)} >>".encode())
objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>")
objects.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>")
for i,s in enumerate(streams):
    objects.append(f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents {6+i*2} 0 R >>".encode())
    objects.append(b"<< /Length "+str(len(s)).encode()+b" >>\nstream\n"+s+b"\nendstream")

out=b"%PDF-1.4\n"; offsets=[]
for i,obj in enumerate(objects,1):
    offsets.append(len(out))
    out+=f"{i} 0 obj\n".encode()+obj+b"\nendobj\n"
xref=len(out)
out+=f"xref\n0 {len(objects)+1}\n0000000000 65535 f \n".encode()
for off in offsets:
    out+=f"{off:010d} 00000 n \n".encode()
out+=f"trailer << /Size {len(objects)+1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF".encode()

path="portfolio/static/portfolio/Quinton_Wafula_CV.pdf"
open(path,"wb").write(out)
print("CV created",path,len(out),"bytes",len(pages),"pages")
