import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from matplotlib.animation import FuncAnimation
from matplotlib.collections import LineCollection

# ---------------------------------------------------------
# CONFIGURACIÓN DEL TEMA (Negro Absoluto y Azul Dinámico)
# ---------------------------------------------------------
bg_app = '#000000'       # Fondo principal negro
bg_axes = '#0a0a0a'      # Fondo de los gráficos secundarios (casi negro)
fg_text = '#ffffff'      # Texto blanco
accent_blue = '#00bfff'  # Azul brillante para los vectores dinámicos
grid_color = '#333333'

plt.rcParams['figure.facecolor'] = bg_app
plt.rcParams['text.color'] = fg_text
plt.rcParams['axes.labelcolor'] = fg_text
plt.rcParams['xtick.color'] = fg_text
plt.rcParams['ytick.color'] = fg_text

# Configuración inicial
tau_init = -2.0
delta_init = 2.0
A = np.array([[tau_init/2, (tau_init**2)/4 - delta_init], 
              [1, tau_init/2]])

# Crear figura
fig, (ax_phase, ax_td) = plt.subplots(1, 2, figsize=(14, 6))
plt.subplots_adjust(bottom=0.3, wspace=0.3)

# ---------------------------------------------------------
# PANEL DERECHO: Plano Traza-Determinante
# ---------------------------------------------------------
ax_td.set_facecolor(bg_axes)
t_vals = np.linspace(-5, 5, 100)
d_vals = (t_vals**2) / 4 

ax_td.plot(t_vals, d_vals, color='#ff0055', linestyle='--', alpha=0.8, label=r'$\tau^2 - 4\delta = 0$')
ax_td.axhline(0, color='#555555', linewidth=1.5)
ax_td.axvline(0, color='#555555', linewidth=1.5)
ax_td.set_xlim(-5, 5)
ax_td.set_ylim(-5, 5)
ax_td.set_xlabel(r'Traza ($\tau$)')
ax_td.set_ylabel(r'Determinante ($\delta$)')
ax_td.set_title('Espacio de Parámetros', color=fg_text, weight='bold')
ax_td.grid(True, color=grid_color, linestyle=':', alpha=0.8)

# Indicador actual
punto_actual, = ax_td.plot([tau_init], [delta_init], marker='o', color='#ffffff', markersize=9, zorder=5)

# ---------------------------------------------------------
# PANEL IZQUIERDO: Retrato de Fase (Vectores Curvos Dinámicos)
# ---------------------------------------------------------
ax_phase.set_facecolor(bg_app)
ax_phase.set_xlim(-5, 5)
ax_phase.set_ylim(-5, 5)
ax_phase.set_xlabel('x')
ax_phase.set_ylabel('y')
ax_phase.grid(True, color=grid_color, alpha=0.4, linestyle='--')

# Configuración de las "colas" (trails)
num_vectores = 350
longitud_cola = 12  # Cantidad de fotogramas que "recuerda" cada vector para hacer la curva

# Matriz 3D para guardar el historial: [particula, paso_de_tiempo, coordenada(x,y)]
trazos = np.zeros((num_vectores, longitud_cola, 2))

# Inicializar posiciones aleatorias
pos_iniciales = np.random.uniform(-5, 5, (num_vectores, 2))
for i in range(longitud_cola):
    trazos[:, i, :] = pos_iniciales

# Usamos LineCollection para dibujar eficientemente cientos de líneas
lineas = LineCollection(trazos, colors=accent_blue, linewidths=1.5, alpha=0.8)
ax_phase.add_collection(lineas)

def classify_system(tau, delta):
    if delta < 0: return "Saddle (Punto Silla)"
    if delta == 0: return "Crítico Degenerado"
    if tau == 0: return "Center (Centro)"
    if tau < 0: return "Sink (Sumidero)"
    return "Source (Fuente)"

def update_matrix(val):
    global A
    tau = slider_tau.val
    delta = slider_delta.val
    
    A = np.array([[tau/2, (tau**2)/4 - delta], 
                  [1, tau/2]])
    
    punto_actual.set_data([tau], [delta])
    
    ev = np.linalg.eigvals(A)
    clase = classify_system(tau, delta)
    ax_phase.set_title(f'{clase}\nValores Propios: {ev[0]:.2f}, {ev[1]:.2f}', color=fg_text, weight='bold')
    fig.canvas.draw_idle()

# ---------------------------------------------------------
# MOTOR DE ANIMACIÓN FLUIDA
# ---------------------------------------------------------
def animate(frame):
    global trazos, A
    
    # 1. Desplazar el historial hacia atrás (el punto más viejo desaparece)
    trazos[:, 1:, :] = trazos[:, :-1, :]
    
    # 2. Calcular nueva posición para la "cabeza" del vector (índice 0)
    cabezas = trazos[:, 0, :]
    vx = A[0, 0] * cabezas[:, 0] + A[0, 1] * cabezas[:, 1]
    vy = A[1, 0] * cabezas[:, 0] + A[1, 1] * cabezas[:, 1]
    
    # Normalización para que la animación sea visualmente suave
    velocidad = np.hypot(vx, vy) + 1e-5
    factor = 1 - np.exp(-velocidad / 3) 
    vx_dt = (vx / velocidad) * factor * 0.18
    vy_dt = (vy / velocidad) * factor * 0.18
    
    # Aplicar el paso de tiempo a la cabeza
    trazos[:, 0, 0] += vx_dt
    trazos[:, 0, 1] += vy_dt
    
    # 3. Reciclar vectores que salen de la pantalla o de forma aleatoria
    fuera = (np.abs(trazos[:, 0, 0]) > 5) | (np.abs(trazos[:, 0, 1]) > 5) | (np.random.rand(num_vectores) < 0.015)
    if np.any(fuera):
        nuevas_pos = np.random.uniform(-5, 5, (np.sum(fuera), 2))
        for i in range(longitud_cola):
            trazos[fuera, i, :] = nuevas_pos
            
    # 4. Actualizar las líneas en la pantalla
    lineas.set_segments(trazos)
    return lineas,

# ---------------------------------------------------------
# CONTROLES DESLIZANTES
# ---------------------------------------------------------
ax_tau = plt.axes([0.15, 0.1, 0.65, 0.03], facecolor=bg_axes)
ax_delta = plt.axes([0.15, 0.05, 0.65, 0.03], facecolor=bg_axes)

slider_tau = Slider(ax_tau, r'Traza ($\tau$)', -5.0, 5.0, valinit=tau_init, color='#ff0055')
slider_delta = Slider(ax_delta, r'Det ($\delta$)', -5.0, 5.0, valinit=delta_init, color='#ff0055')

slider_tau.on_changed(update_matrix)
slider_delta.on_changed(update_matrix)

update_matrix(None)

# Bajar el interval a 20ms para hacer los trazos más fluidos
ani = FuncAnimation(fig, animate, interval=20, blit=False, cache_frame_data=False)

plt.show()