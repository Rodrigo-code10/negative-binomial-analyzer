import numpy as np
import matplotlib
matplotlib.use("QtAgg")
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

BG_CARD = "#222436"
COLOR_BARRA = "#4b56b8"
COLOR_TEXTO = "#c9cdf0"
COLOR_NORMAL = "#ff79c6"


class GraficaForma(FigureCanvas):
    def __init__(self, modo):
        self.modo = modo
        self.fig = Figure(figsize=(5, 4), facecolor=BG_CARD)
        super().__init__(self.fig)
        self.ax = self.fig.add_subplot(111)
        self.limpiar()

    def _estilo_eje(self):
        ax = self.ax
        ax.set_facecolor(BG_CARD)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        for s in ("left", "bottom"):
            ax.spines[s].set_color("#3a3d5c")
        ax.tick_params(colors=COLOR_TEXTO, labelsize=9)
        ax.set_xlabel("z = (k − μ) / σ", color=COLOR_TEXTO)
        ax.set_ylabel("σ · P(X = k)", color=COLOR_TEXTO)
        ax.grid(axis="y", color="#323450", linewidth=0.6, alpha=0.7)
        ax.set_axisbelow(True)

    def limpiar(self):
        self.ax.clear()
        self._estilo_eje()
        self.ax.text(0.5, 0.5, "Aquí irá la gráfica", ha="center", va="center",
                     color="#5b5f80", style="italic",
                     transform=self.ax.transAxes)
        self.ax.set_xticks([])
        self.ax.set_yticks([])
        self.draw_idle()

    def graficar(self, xs, ys, media, sigma, alfa3, alfa4):
        self.ax.clear()
        self._estilo_eje()

        xs = np.asarray(xs, dtype=float)
        ys = np.asarray(ys, dtype=float)
        z = (xs - media) / sigma
        h = ys * sigma                      # densidad estandarizada
        ancho = 0.8 / sigma

        # Referencia: normal estándar
        zz = np.linspace(min(z.min(), -4), max(z.max(), 4), 400)
        normal = np.exp(-zz ** 2 / 2) / np.sqrt(2 * np.pi)

        self.ax.bar(z, h, width=ancho, color=COLOR_BARRA, zorder=2)
        self.ax.plot(zz, normal, color=COLOR_NORMAL, linewidth=1.8, zorder=3)

        if self.modo == "asimetria":
            self._asimetria(alfa3, h)
        else:
            self._curtosis(alfa4, h)

        self.ax.set_xlim(min(z.min(), -4) - 0.3, max(z.max(), 4) + 0.3)
        self.fig.tight_layout()
        self.draw_idle()

    def _asimetria(self, alfa3, h):
        self.ax.set_ylim(0, max(h.max(), 0.4) * 1.2)

        if alfa3 is None:
            texto = "Asimetría no definida"
        else:
            lado = "derecha" if alfa3 > 0 else "izquierda"
            texto = f"α₃ = {alfa3:.4f}"
            if abs(alfa3) > 1e-9:
                texto += f"  (cola larga a la {lado})"
            else:
                texto += "  (simétrica)"

        handles = [
            Line2D([0], [0], color=COLOR_NORMAL, label="Normal (referencia)"),
            Patch(facecolor=COLOR_BARRA, label="Binomial negativa"),
            Patch(facecolor="none", edgecolor="none", label=texto),
        ]
        self._leyenda(handles)

    def _curtosis(self, alfa4, h):
        self.ax.set_yscale("log")
        self.ax.set_ylim(1e-5, max(h.max(), 0.4) * 3)

        if alfa4 is None:
            texto = "Curtosis no definida"
        else:
            exceso = alfa4 - 3
            tipo = ("leptocúrtica" if exceso > 1e-9 else
                    "platicúrtica" if exceso < -1e-9 else
                    "mesocúrtica")
            texto = f"α₄ = {alfa4:.4f}  (exceso = {exceso:.4f}, {tipo})"

        handles = [
            Line2D([0], [0], color=COLOR_NORMAL, label="Normal (referencia α₄ = 3)"),
            Patch(facecolor=COLOR_BARRA, label="Binomial negativa"),
            Patch(facecolor="none", edgecolor="none", label=texto),
        ]
        self._leyenda(handles)

    def _leyenda(self, handles):
        leg = self.ax.legend(handles=handles, loc="upper right",
                             frameon=True, fontsize=8.5)
        leg.get_frame().set_facecolor("#2a2d45")
        leg.get_frame().set_edgecolor("#3a3d5c")
        for t in leg.get_texts():
            t.set_color(COLOR_TEXTO)