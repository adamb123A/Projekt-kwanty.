import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

x = np.linspace(0, 100, 1000)
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(10, 8))


line1, = ax1.plot(x, np.zeros_like(x), 'b-', alpha=0.6) 
line2, = ax2.plot(x, np.zeros_like(x), 'g-', alpha=0.6) 
line3, = ax3.plot(x, np.zeros_like(x), 'r-', alpha=0.6)


p_marker1, = ax1.plot([], [], 'bo', label='Faza (vp)')
g_marker1, = ax1.plot([], [], 'ro', label='Grupa (vg)')
p_marker2, = ax2.plot([], [], 'bo')
g_marker2, = ax2.plot([], [], 'ro')
p_marker3, = ax3.plot([], [], 'bo')
g_marker3, = ax3.plot([], [], 'ro')


v_line1 = ax1.axvline(0, color='r', alpha=0.3)
v_line2 = ax2.axvline(0, color='r', alpha=0.3)
v_line3 = ax3.axvline(0, color='r', alpha=0.3)

for ax in [ax1, ax2, ax3]: 
    ax.set_ylim(-2.5, 2.5)
    ax.set_xlim(0, 100)
    ax.grid(True, linestyle='--', alpha=0.3)

ax1.set_title("1. Dyspersja normalna (vg < vp)")
ax2.set_title("2. Brak dyspersji (vg = vp)")
ax3.set_title("3. Dyspersja anomalna (vg > vp)")
ax1.legend(loc='upper right')


params = [
    (1.0, 1.1, 1.2, 1.25), # vg = 0.5, vp = 1.16  (vg < vp)
    (1.0, 1.1, 1.0, 1.1),  # vg = 1.0, vp = 1.0   (vg = vp)
    (1.0, 1.1, 0.5, 0.8)   # vg = 3.0, vp = 0.61  (vg > vp)
]

def update(t):
    res = []
    for i, (line, p_mark, g_mark, v_line, p) in enumerate(zip(
            [line1, line2, line3], 
            [p_marker1, p_marker2, p_marker3], 
            [g_marker1, g_marker2, g_marker3],
            [v_line1, v_line2, v_line3],
            params)):
        
        k1, k2, w1, w2 = p
        y = np.cos(k1*x - w1*t) + np.cos(k2*x - w2*t)
        line.set_ydata(y)
        
        
        vp = (w1 + w2) / (k1 + k2)
        vg = (w2 - w1) / (k2 - k1)
        
        
        pos_p = (vp * t) % 100
        pos_g = (vg * t) % 100
        
        
        y_p = np.cos(k1*pos_p - w1*t) + np.cos(k2*pos_p - w2*t)
        
        p_mark.set_data([pos_p], [y_p])
        g_mark.set_data([pos_g], [2.2])
        v_line.set_xdata([pos_g])
        
        res.extend([line, p_mark, g_mark, v_line])
    return res

ani = FuncAnimation(fig, update, frames=np.linspace(0, 200, 1000), interval=20, blit=True)
plt.tight_layout()
plt.show()