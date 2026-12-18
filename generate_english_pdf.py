import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np, os

OUT_DIR = r"C:\bk\New folder"
IMG_DIR = os.path.join(OUT_DIR, "diagrams_en")
os.makedirs(IMG_DIR, exist_ok=True)

# ---------- 1. DevOps Infinity ----------
labels = ["Plan","Code","Build","Test","Release","Deploy","Operate","Monitor"]
colors = ["#2563a8","#2e7fb8","#3a9e6b","#3a9e6b","#f2b705","#f2b705","#e8437a","#e8437a"]
# Gerono lemniscate
t = np.linspace(0, 2*np.pi, 2000)
x = np.cos(t)
y = np.sin(t)*np.cos(t)
fig, ax = plt.subplots(figsize=(10,4.2))
fig.patch.set_facecolor("white"); ax.set_facecolor("white")
n=len(labels)
for i in range(n):
    t0 = i*2*np.pi/n; t1=(i+1)*2*np.pi/n
    mask=(t>=t0)&(t<=t1)
    ax.plot(x[mask]*3.2, y[mask]*3.2, color=colors[i], lw=24, solid_capstyle="butt")
    tm=(t0+t1)/2
    xm=np.cos(tm)*3.2; ym=np.sin(tm)*np.cos(tm)*3.2
    dx=-np.sin(tm); dy=np.cos(2*tm)
    ang=np.degrees(np.arctan2(dy,dx))
    if ang>90: ang-=180
    if ang<-90: ang+=180
    ax.text(xm, ym, labels[i], ha="center", va="center", fontsize=11, weight="bold", color="white", rotation=ang, rotation_mode="anchor")
ax.set_xlim(-3.9,3.9); ax.set_ylim(-2.1,2.1); ax.axis("off"); ax.set_aspect("equal")
plt.tight_layout(pad=0.2)
p1=os.path.join(IMG_DIR,"devops_infinity.png"); plt.savefig(p1,dpi=300,bbox_inches="tight"); plt.close()

# ---------- 2. 7Cs Donut ----------
labels7=["1. Continuous\nDevelopment","2. Continuous\nIntegration","3. Continuous\nTesting","4. Continuous\nDeployment/\nDelivery","5. Continuous\nFeedback","6. Continuous\nMonitoring","7. Continuous\nOperations"]
colors7=["#5b6ee1","#2f3e9e","#c33cc3","#ffce00","#3a6fe0","#b13ac3","#ffce00"]
fig, ax = plt.subplots(figsize=(7.5,5.2))
wedges,_ = ax.pie([1]*7, colors=colors7, startangle=90, counterclock=False,
                  wedgeprops=dict(width=0.42, edgecolor="white", linewidth=2))
for idx,(w,lab) in enumerate(zip(wedges,labels7),1):
    ang=np.deg2rad((w.theta1+w.theta2)/2)
    r=0.79; x=np.cos(ang)*r; y=np.sin(ang)*r
    # number inside wedge
    ax.text(x,y,str(idx),ha="center",va="center",fontsize=14,weight="bold",color="white" if idx not in (4,7) else "black")
    # full name outside
    r2=1.12; x2=np.cos(ang)*r2; y2=np.sin(ang)*r2
    name=lab.split(". ",1)[1].replace("\n"," ")
    c=np.cos(ang)
    ha="left" if c>0.35 else ("right" if c<-0.35 else "center")
    if ha=="center": y2=np.sin(ang)*1.28
    ax.text(x2,y2,name,ha=ha,va="center",fontsize=9,weight="bold",color="black")
ax.set_xlim(-2.3,2.3); ax.set_ylim(-1.55,1.55)
ax.text(0,0,"7Cs\nof\nDevOps",ha="center",va="center",fontsize=16,weight="bold")
ax.set_title("",pad=0)
plt.tight_layout()
p2=os.path.join(IMG_DIR,"devops_7cs.png"); plt.savefig(p2,dpi=300,bbox_inches="tight"); plt.close()

# ---------- 3. Agile circular ----------
fig, ax = plt.subplots(figsize=(6.5,5.5))
ag_labels=["1\nRequirements","2\nDesign","3\nDevelopment","4\nTesting","5\nDeployment","6\nReview"]
ag_colors=["#ff5a5a","#ff9e57","#ffc61a","#5b6ee1","#2ebaa5","#4caf50"]
wedges,_ = ax.pie([1]*6, colors=ag_colors, startangle=90, counterclock=False,
                  wedgeprops=dict(width=0.38, edgecolor="white", linewidth=2))
for idx,(w,lab) in enumerate(zip(wedges,ag_labels),1):
    ang=np.deg2rad((w.theta1+w.theta2)/2); r=0.81
    ax.text(np.cos(ang)*r,np.sin(ang)*r,str(idx),ha="center",va="center",fontsize=14,weight="bold",color="white")
    name=lab.split("\n",1)[1]
    r2=1.12; c=np.cos(ang); ha="left" if c>0.35 else ("right" if c<-0.35 else "center"); yy=np.sin(ang)*(1.28 if ha=="center" else r2)
    ax.text(np.cos(ang)*r2,yy,name,ha=ha,va="center",fontsize=10,weight="bold",color="black")
ax.set_xlim(-1.9,1.9); ax.set_ylim(-1.55,1.55)
ax.text(0,0,"AGILE",ha="center",va="center",fontsize=20,weight="bold")
plt.tight_layout()
p3=os.path.join(IMG_DIR,"agile.png"); plt.savefig(p3,dpi=300,bbox_inches="tight"); plt.close()

# ---------- 4. Waterfall ----------
fig, ax = plt.subplots(figsize=(6.2,5.8))
ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
steps=["REQUIREMENTS","DESIGN","IMPLEMENTATION","TESTING","DEPLOYMENT","MAINTENANCE"]
for i,s in enumerate(steps):
    y=8.8-i*1.42
    x=0.8 + (i%2)*2.2
    box=patches.FancyBboxPatch((x,y-0.45),4.6,0.9,boxstyle="round,pad=0.08,rounding_size=0.15",fc="#a8c3cf",ec="#7aa5b5")
    ax.add_patch(box)
    ax.text(x+2.3,y,s,ha="center",va="center",fontsize=11,weight="bold")
    if i<5:
        x2 = x+4.6 if i%2==0 else x
        # arrow down curved-ish straight
        ax.annotate("", xy=(x2+0.9 if i%2==0 else x+0.9, y-1.05), xytext=(x2, y-0.45),
                    arrowprops=dict(arrowstyle="->", color="#3a6ea5", lw=2.2, connectionstyle="arc3,rad=0.25"))
plt.tight_layout(pad=0.2)
p4=os.path.join(IMG_DIR,"waterfall.png"); plt.savefig(p4,dpi=300,bbox_inches="tight"); plt.close()

print("diagrams done", p1,p2,p3,p4)

# ---------- PDF ----------
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image,
                                KeepTogether, HRFlowable, Table, TableStyle, ListFlowable, ListItem)
from reportlab.lib import colors

pdf_path=os.path.join(OUT_DIR,"DevOps_Waterfall_Agile_English_10Mark_QA.pdf")

RED=HexColor("#cc0000"); GREEN=HexColor("#009245"); DARK=HexColor("#111111")
BLUE=HexColor("#1f4e79")

sTitle=ParagraphStyle("Title",fontName="Helvetica-Bold",fontSize=22,leading=26,alignment=TA_CENTER,textColor=black,spaceAfter=4)
sSub=ParagraphStyle("Sub",fontName="Helvetica",fontSize=11,leading=14,alignment=TA_CENTER,textColor=HexColor("#555555"),spaceAfter=6)
sQ=ParagraphStyle("Q",fontName="Helvetica-Bold",fontSize=14,leading=18,textColor=RED,spaceBefore=14,spaceAfter=8,keepWithNext=True)
sH=ParagraphStyle("H",fontName="Helvetica-Bold",fontSize=12,leading=15,textColor=RED,spaceBefore=10,spaceAfter=4,keepWithNext=True)
sHg=ParagraphStyle("Hg",fontName="Helvetica-Bold",fontSize=12,leading=15,textColor=GREEN,spaceBefore=10,spaceAfter=4,keepWithNext=True)
sBody=ParagraphStyle("Body",fontName="Helvetica",fontSize=10.5,leading=14.5,alignment=TA_JUSTIFY,spaceAfter=3,leftIndent=14,firstLineIndent=0)
sBullet=ParagraphStyle("Bullet",parent=sBody,leftIndent=22,firstLineIndent=0,bulletIndent=10,spaceAfter=2)
sTools=ParagraphStyle("Tools",fontName="Helvetica-Bold",fontSize=10.5,leading=14,spaceAfter=2,leftIndent=0)
sExample=ParagraphStyle("Ex",fontName="Helvetica-Bold",fontSize=10.5,leading=14,spaceAfter=6)
sNormal=ParagraphStyle("Normal",fontName="Helvetica",fontSize=10.5,leading=14.5,alignment=TA_JUSTIFY,spaceAfter=4)
sCaption=ParagraphStyle("Cap",fontName="Helvetica-Oblique",fontSize=9,leading=11,alignment=TA_CENTER,textColor=HexColor("#444444"),spaceBefore=2,spaceAfter=8)
sList=ParagraphStyle("List",parent=sBody,leftIndent=20,spaceAfter=2)

def bullets(items):
    return [Paragraph(f"•&nbsp;&nbsp;{t}", sBullet) for t in items]
def phase(num,title,bul,tools=None,example=None,green=False):
    els=[]
    st=sHg if green else sH
    els.append(Paragraph(f"{num}. {title}", st))
    els.extend(bullets(bul))
    if tools: els.append(Paragraph(f"Tools: {tools}", sTools))
    if example: els.append(Paragraph(f"Example: <font color=\"#000000\">{example}</font>", sExample))
    return els
def numbered(items):
    return [Paragraph(f"{i}.&nbsp;&nbsp;{t}", sList) for i,t in enumerate(items,1)]
def img_fit(path, max_w_mm):
    from PIL import Image as PILImage
    with PILImage.open(path) as im:
        w,h=im.size
    max_w=max_w_mm*mm
    return Image(path,width=max_w,height=max_w*h/w)

story=[]
story.append(Paragraph("10 MARK Q&amp;A", sTitle))
story.append(Paragraph("DevOps Life Cycle &nbsp;|&nbsp; DevOps — 7Cs &nbsp;|&nbsp; Waterfall Model &nbsp;|&nbsp; Agile Model", sSub))
story.append(HRFlowable(width="100%",thickness=1.2,color=black,spaceAfter=6,spaceBefore=4))
story.append(Paragraph("<b>English Version</b>", ParagraphStyle("ev",parent=sSub,fontName="Helvetica-Bold",textColor=RED,fontSize=12)))
story.append(Spacer(1,4))

# Q1
story.append(Paragraph("Q1. Explain the eight phases of the DevOps Life Cycle in detail with a neat diagram.", sQ))
story.append(img_fit(p1,165))
story.append(Paragraph("Fig. 1: DevOps Life Cycle — Infinity Loop (Plan → Code → Build → Test → Release → Deploy → Operate → Monitor)", sCaption))
story.append(Paragraph("DevOps is a practice that combines software development (Dev) and IT operations (Ops). The DevOps Life Cycle is continuous and repeats through eight phases, forming an infinity loop. Each phase is explained below:", sNormal))

story += phase(1,"Plan",
 ["Requirements for the software are collected.",
  "The aim/purpose and functions of the project are decided.",
  "Tasks and the schedule are planned."],
 example="Determining the requirements for software to register student details.")

story += phase(2,"Code",
 ["Programs are written according to the planned requirements.",
  "Different parts of the software are created.",
  "Code changes are stored in a Version Control System."],
 tools="Git, GitHub.",
 example="Writing a Java program to register details such as student name and registration number.")

story += phase(3,"Build",
 ["The written programs are integrated.",
  "Source code is converted into executable software.",
  "Errors that occur during the build are detected."],
 tools="Maven, Gradle, Jenkins.",
 example="Integrating Java programs to create an executable JAR file.")

story += phase(4,"Test",
 ["The created software is tested to check whether it works correctly.",
  "Bugs/errors in the programs are detected.",
  "The quality of the software is ensured."],
 tools="JUnit, Selenium.",
 example="Testing whether student details are saved correctly in the database.")

story += phase(5,"Release",
 ["The software version that has passed testing is prepared for release.",
  "The details of the new version are verified.",
  "Approval and arrangements for the release are made."],
 tools="Jenkins, Git.",
 example="Preparing a new version of the Student Management System for release.")

story += phase(6,"Deploy",
 ["The prepared software is installed on a server or in a cloud environment.",
  "The software is made available for users to use.",
  "This task can be automated."],
 tools="Docker, Kubernetes, Ansible.",
 example="Installing the Student Management System on a server and making it usable by users.")

story += phase(7,"Operate",
 ["Ensures that the installed software continues to run.",
  "The server and database are maintained.",
  "Operational problems in the software are rectified."],
 tools="Docker, Kubernetes, Ansible.",
 example="Ensuring that the software for registering student details runs without interruption.")

story += phase(8,"Monitor",
 ["The operation of the software is continuously monitored.",
  "Performance, errors and server usage are monitored.",
  "Problems, if any, can be detected immediately.",
  "Information obtained through monitoring is used for the next improvement."],
 tools="Prometheus, Grafana, Nagios.",
 example="Monitoring whether the website is working correctly and how the server is performing.")

# Q2
story.append(Paragraph("Q2. Explain DevOps — 7C (Seven C's) in detail.", sQ))
story.append(Paragraph("The Seven C's of DevOps are:", sNormal))
for i,t in enumerate(["Continuous Development","Continuous Integration","Continuous Testing","Continuous Deployment / Delivery","Continuous Feedback","Continuous Monitoring","Continuous Operations"],1):
    story.append(Paragraph(f"{i}.&nbsp;&nbsp;{t}", sList))
story.append(Spacer(1,6))
# diagram + list side by side as table
img7=img_fit(p2,150)
story.append(img7)
story.append(Paragraph("Fig. 2: The 7Cs of DevOps", sCaption))

story += phase(1,"Continuous Development",
 ["Requirements for the software are identified.",
  "The software is designed and programs are written.",
  "New features are created."],
 tools="")
story.append(Paragraph("<b>Tools used:</b>", ParagraphStyle("tu",parent=sTools,textColor=GREEN)))
story.extend(bullets(["<b>Git</b> — to maintain code changes.",
                      "<b>GitHub</b> — to store and share programs.",
                      "<b>Jira</b> — to plan and track tasks."]))

story += phase(2,"Continuous Integration",
 ["Programs written by many programmers are combined/integrated.",
  "Every program change is integrated and built.",
  "Errors in programs are detected right at the beginning."])
story.append(Paragraph("<b>Tools used:</b>", ParagraphStyle("tu2",parent=sTools,textColor=GREEN)))
story.extend(bullets(["<b>Jenkins</b> — to automate the build process.",
                      "<b>GitHub</b> — to manage program changes.",
                      "<b>Maven</b> — to build Java programs."]))

story += phase(3,"Continuous Testing",
 ["The software is tested automatically.",
  "Bugs/errors in the programs are detected.",
  "The quality of the software is ensured."])
story.append(Paragraph("<b>Tools used:</b>", ParagraphStyle("tu3",parent=sTools,textColor=GREEN)))
story.extend(bullets(["<b>JUnit</b> — to test Java programs.",
                      "<b>Selenium</b> — to test websites.",
                      "<b>SonarQube</b> — to analyse the quality of the code."]))

story += phase(4,"Continuous Deployment",
 ["Software that has passed testing is installed on the server.",
  "New software versions are provided to users.",
  "The deployment process is automated."])
story.append(Paragraph("<b>Tools used:</b>", ParagraphStyle("tu4",parent=sTools,textColor=GREEN)))
story.extend(bullets(["<b>Docker</b> — to run the software in a container.",
                      "<b>Kubernetes</b> — to manage containers.",
                      "<b>Ansible</b> — to automate deployment tasks."]))

story += phase(5,"Continuous Monitoring",
 ["The operation of the software is monitored continuously.",
  "Server performance and errors are monitored.",
  "Problems in the service are detected."])
story.append(Paragraph("<b>Tools used:</b>", ParagraphStyle("tu5",parent=sTools,textColor=GREEN)))
story.extend(bullets(["<b>Nagios</b> — for server monitoring.",
                      "<b>Prometheus</b> — to collect performance metrics.",
                      "<b>Grafana</b> — to display monitoring details graphically."]))

story += phase(6,"Continuous Feedback",
 ["Opinions/feedback are received from users.",
  "Shortcomings in the software are identified.",
  "Improvements are made based on user feedback."])
story.append(Paragraph("<b>Tools used:</b>", ParagraphStyle("tu6",parent=sTools,textColor=GREEN)))
story.extend(bullets(["<b>Jira</b> — to track bugs and feedback.",
                      "<b>Slack</b> — for communication among team members.",
                      "<b>GitHub Issues</b> — to record bugs and improvement requests."]))

story += phase(7,"Continuous Operations",
 ["It is ensured that the software continues to run.",
  "Server maintenance and bug fixing are carried out.",
  "Service availability is ensured."])
story.append(Paragraph("<b>Tools used:</b>", ParagraphStyle("tu7",parent=sTools,textColor=GREEN)))
story.extend(bullets(["<b>Kubernetes</b> — to manage container operations.",
                      "<b>Ansible</b> — to automate server maintenance tasks.",
                      "<b>Docker</b> — to run application containers."]))

# Q3 Waterfall
story.append(Paragraph("Q3. Explain the Waterfall Model in detail. Write its advantages and disadvantages.", sQ))
story.append(img_fit(p4,110))
story.append(Paragraph("Fig. 3: Waterfall Model — phases flow sequentially, one after another", sCaption))
story.append(Paragraph("The six phases of the Waterfall Model are:", sNormal))
for i,t in enumerate(["Requirements","Design","Implementation","Testing","Deployment","Maintenance"],1):
    story.append(Paragraph(f"{i}.&nbsp;&nbsp;{t}", sList))

story += phase(1,"Requirement Analysis",[
 "Customer requirements are collected.",
 "What features should be present in the software is decided.",
 "Requirements are prepared as a document."],
 tools="Microsoft Word, Microsoft Excel.", green=True)

story += phase(2,"System Design",[
 "The structure of the software is designed.",
 "Database, User Interface and System Architecture are decided.",
 "How the software should function is planned."],
 tools="Draw.io, StarUML, MySQL Workbench.", green=True)

story += phase(3,"Implementation",[
 "Programs are written based on the design.",
 "Every part of the software is created.",
 "The required programming languages are used."],
 tools="Eclipse, Visual Studio Code, Java, Python.", green=True)

story += phase(4,"Testing",[
 "The created software is tested.",
 "Bugs/errors in the programs are detected.",
 "It is ensured that the software works correctly."],
 tools="JUnit, Selenium, Postman.", green=True)

story += phase(5,"Deployment",[
 "The tested software is released for users' use.",
 "It is installed on the required server.",
 "Users start using the software."],
 tools="Docker, Jenkins, Apache Tomcat.", green=True)

story += phase(6,"Maintenance",[
 "After the software is released, it is maintained continuously.",
 "Bugs reported by users are rectified.",
 "The software is updated as required."],
 tools="Git, Jira, Nagios.", green=True)

story.append(Paragraph("Advantages of the Waterfall Model", sHg))
story.extend(numbered([
 "Simple and easy-to-understand method.",
 "There is a clear process for every phase.",
 "Documentation is easy.",
 "Planning and managing are easy.",
 "Suitable for small projects with clear requirements.",
]))

story.append(Paragraph("Disadvantages of the Waterfall Model", sHg))
story.extend(numbered([
 "Making a change in a phase is difficult.",
 "Users can fully test the software only after it is completely developed at the end.",
 "It may take more time.",
 "If customer requirements change, implementation becomes difficult.",
 "Detecting bugs right at the beginning is challenging.",
]))

# Q4 Agile
story.append(Paragraph("Q4. Explain the Agile Model in detail. Write its advantages and disadvantages.", sQ))
story.append(img_fit(p3,140))
story.append(Paragraph("Fig. 4: Agile Model — developed in small cycles (Iterations / Sprints)", sCaption))
story.append(Paragraph("In the Agile Model, software is developed in many small cycles (<b>Iterations / Sprints</b>).", sNormal))
story.append(Paragraph("The six phases of the Agile Model are:", sNormal))
for i,t in enumerate(["Requirements Gathering","Design","Development","Testing","Deployment","Review"],1):
    story.append(Paragraph(f"{i}.&nbsp;&nbsp;{t}", sList))

story.append(Paragraph("Agile Model — Phases", sHg))
story += phase(1,"Requirement Gathering",[
 "Customer requirements are collected.",
 "Requirements are divided into small tasks.",
 "User Stories are created."],
 tools="Jira, Trello.", green=True)

story += phase(2,"Design",[
 "The structure of the software is designed.",
 "Database and User Interface are designed.",
 "The required technologies are selected."],
 tools="Figma, Draw.io, StarUML.", green=True)

story += phase(3,"Development",[
 "Programmers write programs for the software.",
 "Small features are created.",
 "New facilities are added in every Sprint."],
 tools="Eclipse, Visual Studio Code, Git, GitHub.", green=True)

story += phase(4,"Testing",[
 "Every created feature is tested.",
 "Bugs are detected and rectified.",
 "The quality of the software is ensured."],
 tools="JUnit, Selenium, Postman.", green=True)

story += phase(5,"Deployment",[
 "The created software is released to users.",
 "New features are added gradually.",
 "The software is continuously improved."],
 tools="Jenkins, Docker, Kubernetes.", green=True)

story += phase(6,"Review and Feedback",[
 "The released software is shown to the customer.",
 "Opinions are received from the customer.",
 "Based on the opinions, new requirements are identified.",
 "Tasks for the next Sprint are planned."],
 tools="Jira, Slack, Microsoft Teams.", green=True)

story.append(Paragraph("Advantages of the Agile Model", sHg))
story.extend(numbered([
 "Software is created quickly.",
 "Importance is given to customer opinions.",
 "Changes can be made according to requirements.",
 "Bugs are detected right at the beginning.",
 "Good cooperation among team members.",
 "Customer satisfaction increases.",
]))

story.append(Paragraph("Disadvantages of the Agile Model", sHg))
story.extend(numbered([
 "Frequent planning is required.",
 "Continuous participation of the customer is necessary.",
 "It is difficult to estimate the total cost and duration of the project.",
 "Skilled team members are required.",
 "Documentation may be given less importance at times.",
]))

def img_fit(path, max_w_mm):
    from PIL import Image as PILImage
    with PILImage.open(path) as im:
        w,h=im.size
    max_w=max_w_mm*mm
    return Image(path,width=max_w,height=max_w*h/w)

def footer(canvas,doc):
    canvas.saveState()
    canvas.setFont("Helvetica",8); canvas.setFillColor(HexColor("#666666"))
    canvas.drawString(18*mm,12*mm,"10 MARK Q&A — English Version  |  DevOps | Waterfall Model | Agile Model")
    canvas.drawRightString(A4[0]-18*mm,12*mm,f"Page {doc.page}")
    canvas.restoreState()

doc=SimpleDocTemplate(pdf_path,pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=16*mm,bottomMargin=18*mm,
                      title="10 Mark Q&A - English - DevOps, Waterfall, Agile",author="English Version")
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print("PDF:",pdf_path)
