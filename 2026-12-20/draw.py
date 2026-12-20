import cairocffi as cairo, math
def rgb(h,a=1): h=h.lstrip('#'); return (int(h[0:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,a)
NAVY,PANEL,ACCENT,ORANGE,SOFT,MUTED='#0B2239','#13304D','#4FB3E8','#F2A65A','#C9D6E3','#A9BBCC'

# ---------- icon: fan proudly holding the ball overhead (matches the fence icon's line style) ----------
def icon(path, bg=False):
    S=4; W,H=190,170
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W*S,H*S); c=cairo.Context(s); c.scale(S,S)
    if bg: c.set_source_rgba(*rgb('#15304C')); c.paint()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    ground=158; cx=92
    c.set_source_rgba(*rgb(SOFT)); c.set_line_width(6); c.move_to(14,ground); c.line_to(176,ground); c.stroke()
    c.set_line_width(12)
    hip=(cx,122); neck=(cx,88)
    c.move_to(*hip); c.line_to(cx-15,ground-7); c.stroke()          # legs
    c.move_to(*hip); c.line_to(cx+15,ground-7); c.stroke()
    c.move_to(*hip); c.line_to(*neck); c.stroke()                   # torso
    hand=(cx+16,40)
    c.move_to(cx+2,90); c.line_to(*hand); c.stroke()                # arm straight up
    c.move_to(cx-2,92); c.line_to(cx-20,106); c.line_to(cx-5,119); c.stroke()   # hand on hip
    c.arc(cx-5,73,10,0,2*math.pi); c.fill()                         # head
    bx,by=hand[0]+1,hand[1]-11
    c.set_source_rgba(*rgb(NAVY)); c.arc(bx,by,11.5,0,2*math.pi); c.fill()
    c.set_source_rgba(1,1,1,1); c.arc(bx,by,8.5,0,2*math.pi); c.fill()
    c.set_source_rgba(*rgb(ACCENT)); c.set_line_width(4)            # proud "look!" rays
    for ang in (-165,-128,-90,-52,-15):
        a=math.radians(ang); r0,r1=17,27
        c.move_to(bx+math.cos(a)*r0,by+math.sin(a)*r0); c.line_to(bx+math.cos(a)*r1,by+math.sin(a)*r1); c.stroke()
    s.write_to_png(path)

# ---------- banner for the Offensive Player box ----------
def banner(path):
    S=3; W,H=232,64
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W*S,H*S); c=cairo.Context(s); c.scale(S,S)
    r=6
    c.new_sub_path(); c.arc(W-r,r,r,-math.pi/2,0); c.arc(W-r,H-r,r,0,math.pi/2); c.arc(r,H-r,r,math.pi/2,math.pi); c.arc(r,r,r,math.pi,1.5*math.pi); c.close_path()
    c.set_source_rgba(*rgb(ORANGE)); c.fill()
    def t(txt,x,y,size,face,bold,italic,col,sp=0):
        c.select_font_face(face,cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
        c.set_font_size(size); c.set_source_rgba(*rgb(col))
        for ch in txt:
            c.move_to(x,y); c.show_text(ch); x+=c.text_extents(ch)[4]+sp*size
    t('SKIPPING TODAY',14,22,11,'Barlow Condensed',True,False,NAVY,0.18)
    t('Getting its own session soon',14,48,19,'Barlow Condensed',True,True,NAVY)
    s.write_to_png(path)

icon('rbr-fan-proud-ball.png'); icon('preview-icon.png',bg=True); banner('rbr-own-session-banner.png')
