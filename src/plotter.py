import matplotlib
matplotlib.use("QtAgg")
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
from PySide6.QtCore import QEasingCurve, QVariantAnimation

BG_CARD = "#222436"
COLOR_BARRA = "#4b56b8"
COLOR_K = "#ffb86c"
COLOR_TEXTO = "#c9cdf0"
COLOR_MEDIA = "#50fa7b"
COLOR_SIGMA = "#8be9fd"

class GraficaPMF(FigureCanvas):

    def __init__(self):
        self.fig = Figure(figsize=(5, 4), facecolor=BG_CARD)
        super().__init__(self.fig)
        self.ax = self.fig.add_subplot(111)
        self._anim = None
        self._estilo_vacio()

    def _estilo_eje(self):
        ax = self.ax
        ax.set_facecolor(BG_CARD)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        for s in ("left", "bottom"):
            ax.spines[s].set_color("#3a3d5c")
        ax.tick_params(colors=COLOR_TEXTO, labelsize=9)
        ax.set_xlabel("k (ensayo del r-ésimo éxito)", color=COLOR_TEXTO)
        ax.set_ylabel("P(X = k)", color=COLOR_TEXTO)
        ax.grid(axis="y", color="#323450", linewidth=0.6, alpha=0.7)
        ax.set_axisbelow(True)

    def _estilo_vacio(self):
        self.ax.clear()
        self._estilo_eje()
        self.ax.text(0.5, 0.5, "Aquí irá la gráfica", ha="center", va="center",
                     color="#5b5f80", style="italic", transform=self.ax.transAxes)
        self.ax.set_xticks([])
        self.ax.set_yticks([])
        self.draw_idle()

    def limpiar(self):
        if self._anim:
            self._anim.stop()
        self._estilo_vacio()

    def graficar(self, xs, ys, resaltar, media, varianza, sigma, duracion=900):
        if self._anim:
            self._anim.stop()
        self.ax.clear()
        self._estilo_eje()

        colores = [COLOR_K if resaltar(x) else COLOR_BARRA for x in xs]
        barras = self.ax.bar(xs, [0] * len(xs), color=colores, width=0.8)
        self.ax.set_ylim(0, (max(ys) or 1) * 1.18)
        self.ax.set_xlim(xs[0] - 1, xs[-1] + 1)

        # Banda de media ± desviación estándar y línea de la media
        self.ax.axvspan(media - sigma, media + sigma,
                        color=COLOR_SIGMA, alpha=0.12, zorder=0)
        self.ax.axvline(media, color=COLOR_MEDIA, linewidth=1.6,
                        linestyle="--", zorder=3)
        for borde in (media - sigma, media + sigma):
            self.ax.axvline(borde, color=COLOR_SIGMA, linewidth=1.0,
                            linestyle=":", zorder=3)

        handles = [
            Line2D([0], [0], color=COLOR_MEDIA, linestyle="--",
                   label=f"Media μ = {media:.4f}"),
            Patch(facecolor=COLOR_SIGMA, alpha=0.3,
                  label=f"Desv. estándar σ = {sigma:.4f}"),
            Patch(facecolor="none", edgecolor="none",
                  label=f"Varianza σ² = {varianza:.4f}"),
        ]
        leg = self.ax.legend(handles=handles, loc="upper right",
                             frameon=True, fontsize=8.5)
        leg.get_frame().set_facecolor("#2a2d45")
        leg.get_frame().set_edgecolor("#3a3d5c")
        for t in leg.get_texts():
            t.set_color(COLOR_TEXTO)

        self.fig.tight_layout()

        def paso(t):
            for b, y in zip(barras, ys):
                b.set_height(y * t)
            self.draw_idle()

        anim = QVariantAnimation(self)
        anim.setStartValue(0.0)
        anim.setEndValue(1.0)
        anim.setDuration(duracion)
        anim.setEasingCurve(QEasingCurve.OutCubic)
        anim.valueChanged.connect(paso)
        self._anim = anim
        anim.start()