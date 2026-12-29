"""Orthographic projection of z = xy. The marked lines are actual rulings."""
from html import escape


def draw(label):
    def xy(u, v, z=None):
        return (246 + 118*u + 91*v, 153 - 45*u + 64*v - 94*(u*v if z is None else z))

    def pt(*args):
        x, y = xy(*args)
        return f"{x:.2f},{y:.2f}"

    def line(a, b, color, thickness=1, extras=""):
        return f'<path d="M{pt(*a)}L{pt(*b)}" stroke="{color}" stroke-width="{thickness}" {extras}/>'

    svg = [f'<svg viewBox="0 0 500 392" role="img" aria-label="{escape(label)}" xmlns="http://www.w3.org/2000/svg">',
           '<defs><pattern id="dots" x="7" y="7" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".83" fill="#c5d6d3"/></pattern></defs>',
           '<path d="M1 4H499V387H1Z" fill="url(#dots)"/>']
    axes = [((0, 0, -1.7), (0, 0, 1.52)), ((-1.68, 0, 0), (1.78, 0, 0)),
            ((0, -1.78, 0), (0, 1.78, 0))]
    for a, b in axes:
        svg.append(line(a, b, '#79928f', 1, 'stroke-dasharray="4 4"'))
    cells = []
    n = 18
    vals = [2*i/n - 1 for i in range(n+1)]
    for i in range(n):
        for j in range(n):
            a, b, c, d = vals[i], vals[i+1], vals[j], vals[j+1]
            coords = ' '.join([pt(a,c), pt(b,c), pt(b,d), pt(a,d)])
            # Increasing v-u goes towards the viewer.
            z = round(55 - 47*(i+j)/(2*n))
            shade = f"rgb({245-z},{250-z//3},{246-z//2})"
            cells.append((j-i, f'<polygon points="{coords}" fill="{shade}" stroke="#38716f" stroke-width=".78"/>'))
    svg.extend(poly for depth, poly in sorted(cells, key=lambda cell:cell[0]))
    for z in (-1, 1):
        svg.extend([line((-1,z),(1,z),'#205a5b',1.45),line((z,-1),(z,1),'#205a5b',1.45)])
    u, v = -1/3, 2/9
    for a,b,col in [((-1,v),(1,v),'#b94e26'),((u,-1),(u,1),'#104757')]:
        svg.append(line(a,b,"#fbfbf3",5))
        svg.append(line(a,b,col,2.8))
    x,y=xy(u,v)
    svg.append(f'<circle cx="{x}" cy="{y}" r="5.5" stroke="#fffdf7" stroke-width="2.4" fill="#112f3a"/>')
    for x,y,t in [(468,75,'x'),(416,280,'y'),(258,21,'z')]:
        svg.append(f'<text x="{x}" y="{y}" font-family="Georgia,serif" font-style="italic" font-size="19" fill="#344f57">{t}</text>')
    return ''.join(svg)+'</svg>'
