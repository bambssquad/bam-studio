"""Cek overlap antar teks (bbox teks, termasuk kotak latar) pada figure matplotlib. Satuan mm kertas."""
import matplotlib.text as mtext
def text_boxes(fig):
    fig.canvas.draw(); rend=fig.canvas.get_renderer(); out=[]
    W,H=fig.get_size_inches(); sx=W*25.4/fig.bbox.width; sy=H*25.4/fig.bbox.height
    for ax in fig.axes:
        axbb=ax.get_window_extent(rend)
        for t in ax.findobj(mtext.Text):
            if not t.get_visible() or not t.get_text().strip(): continue
            try: bb=mtext.Text.get_window_extent(t,rend)
            except Exception: continue
            if bb.width<=0 or bb.height<=0: continue
            if t.get_clip_on() and t.axes is not None:           # di luar jendela axes -> tidak tampil
                if bb.x1<axbb.x0 or bb.x0>axbb.x1 or bb.y1<axbb.y0 or bb.y0>axbb.y1: continue
            out.append((bb.x0*sx,bb.y0*sy,bb.x1*sx,bb.y1*sy,t.get_text().replace('\n',' | ')[:60]))
    return out
def overlaps(fig,min_area=0.15,shrink=0.15):
    B=text_boxes(fig); B.sort(key=lambda b:b[0]); res=[]
    for i,a in enumerate(B):
        for b in B[i+1:]:
            if b[0]>=a[2]-shrink: break
            w=min(a[2],b[2])-max(a[0],b[0])-shrink; h=min(a[3],b[3])-max(a[1],b[1])-shrink
            if w>0 and h>0 and w*h>=min_area and a[4]!=b[4]: res.append((round(w*h,2),a,b))
    return sorted(res,reverse=True)
