from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from pathlib import Path
from itertools import permutations
from collections import Counter
from csv import DictReader

def make():
    p=Path(__file__).resolve().parent
    rows=list(DictReader((p.parent/'data'/'deletion-3.csv').open(encoding='utf8')))
    c=Canvas(str(p/'examples.pdf'),pagesize=(450,96),invariant=1)
    c.setTitle('Five deletion patterns in order three')
    def label(x,y,s,size,bold=False,color='#102E40'):
        c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
        c.setFillColor(HexColor(color))
        c.drawCentredString(x,y,str(s))
    for a,m in enumerate((0,1,2,10,34)):
        X=45+90*a
        row=rows[m]
        for i in range(3):
            for j in range(3):
                hit=(m>>(3*i+j))&1
                x,y=X+15*(j-1),83-15*i
                c.setFillColor(HexColor('#AD412A' if hit else '#D5E8E6'))
                c.roundRect(x-6.5,y-6.5,13,13,1.7,fill=1,stroke=0)
                if hit:
                    c.setStrokeColor(HexColor('#FFFFFF'))
                    c.setLineWidth(1)
                    for d in [-1,1]:c.line(x-3,y+d*3,x+3,y-d*3)
        count=int(row['affine_components'])
        lab=row['omitted_cells'].replace(' ',', ')
        label(X,34,lab or 'D = { }',9,True,'#315663')
        bonus=int(row['orders'])
        label(X,13,str(count-bonus)+' + '+str(bonus)+' = '+str(count),12,True,'#016C70' if not bonus else '#973E28')
    c.save()
    c=Canvas(str(p/'orders.pdf'),pagesize=(450,61),invariant=1)
    c.setTitle('Orders after deleting the cell (1,2)')
    for a,P in enumerate(('123','132','312','213','231','321')):
        x=37.5+75*a
        wins=P.index('1')<P.index('2')
        col='#007674' if wins else '#53636C'
        label(x,44,' < '.join(P),10,True,col)
        c.setFillColor(HexColor(col))
        c.setLineWidth(1.25)
        c.setStrokeColor(HexColor(col))
        if wins:
            c.line(x,37,x,22)
            c.circle(x,19,2.8,fill=1,stroke=0)
            label(x,5,'T'+''.join(P),9,True,col)
        else:
            c.line(x,37,337.5,18)
    label(337.5,5,'M',10,True,'#53636C')
    c.save()
if __name__=='__main__':make()
