import os; os.environ.setdefault('MAT','paving')
import sys
src=open('make.py').read(); src=src[:src.index("with PdfPages(f'{OUT}/Gamtek")]
exec(src)
U0,U1,V0,V1=[float(x) for x in sys.argv[1:5]]; name=sys.argv[5]
class F:
    def savefig(self,fig):
        ax=[a for a in fig.axes if a.get_xlim()[0]<-20 and a.get_xlim()[1]<=60 and a.get_ylim()[1]>100][0]
        import matplotlib.transforms as T
        p0=ax.transData.transform(l2p(U1,V0)); p1=ax.transData.transform(l2p(U0,V1))
        bb=T.Bbox([p0,p1]).transformed(fig.dpi_scale_trans.inverted()); dpi=900
        fig.savefig(name,dpi=dpi,bbox_inches=bb)
sheet_site(F())
