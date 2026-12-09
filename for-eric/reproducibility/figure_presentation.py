"""Legible, explicit labels shared by every standalone research figure."""
from matplotlib.lines import Line2D

def decorate(fig, number):
    axes = fig.axes
    for index, ax in enumerate(axes):
        if len(axes) > 1:
            title = ax.get_title()
            ax.set_title('')
            ax.set_title('(' + chr(97 + index) + ') ' + title, loc='left', fontsize=10)
        if ax.get_xlabel() == 'x':
            ax.set_xlabel('A mole fraction $x$ (dimensionless)')
        if ax.get_xlabel() == 'A mole fraction x':
            ax.set_xlabel('A mole fraction $x$ (dimensionless)')
        ax.tick_params(labelsize=8.5)
    if number in (2, 8, 14):
        handles, labels = axes[0].get_legend_handles_labels()
        handles += [Line2D([], [], color='#333', ls='-'), Line2D([], [], color='#333', ls='--'), Line2D([], [], color='#333', ls=':')]
        labels += ['Homogeneous', 'Equilibrium', 'Cutoff-limited']
        axes[0].legend(handles, labels, fontsize=7.5, ncols=2)
    fig.tight_layout(rect=[0, .10, 1, .80 if number == 7 else .93], h_pad=1.6, w_pad=1.4)
    fig.text(.5, .066, 'MF: random + ideal site;  R-S: reciprocal + ideal site;  R-C: reciprocal + conditional neighbor',
             fontsize=7.2, ha='center')
    fig.text(.5, .042, 'U-S: independent normalization + ideal site;  U-C: independent normalization + conditional neighbor',
             fontsize=7.2, ha='center')
    calibration = ('$z=6$; $\epsilon/R=50,100,200$ K' if number == 7 else '$z=6$; $\epsilon/R=100$ K')
    fig.text(.5, .016, calibration + ';  mol = mol of sites (energy $\epsilon$: per mol of contacts)',
             fontsize=7.2, ha='center')
