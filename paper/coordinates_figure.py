"""Regenerate coordinates-figure.pdf with ReportLab."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
c=Canvas('coordinates-figure.pdf',pagesize=(444,108),invariant=True)
c.setAuthor("yemaodiaoling-max")
c.setTitle("Entry projection in order six")
colors=['#DBE4E9','#117973','#CF573B']
ink='#173446'
for j,name in enumerate(('A','B','Z')):
    x=30+148*j
    c.setFillColor(HexColor(ink))
    c.setFont('Times-Italic',16)
    c.drawString(x-23,49,name)
    for i in range(6):
        for h in range(6):
            a=1 if i<4 and h>=4 or i>=4 and i==h else (0 if i<4 else 2)
            b=1 if h<4 or h>=4 and h==i else 2
            k=(a,b,1)[j]
            X,Y=x+h*17,87-i*17
            c.setFillColor(HexColor(colors[k]))
            c.roundRect(X,Y,15.7,15.7,1.3,fill=1,stroke=0)
            if j==2:
                c.setFont('Helvetica-Bold',8)
                c.setFillColorRGB(1,1,1)
                c.drawCentredString(X+7.8,Y+5,'B' if h<4 or (h==5 and i>=4) else 'A')
c.showPage()
c.save()
