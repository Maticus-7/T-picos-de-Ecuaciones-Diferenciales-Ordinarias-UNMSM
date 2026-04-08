import numpy as np
import matplotlib.pyplot as plt

# Función para limpiar los ejes y centrarlos como en los libros de texto
def configurar_ejes(ax):
    ax.spines['left'].set_position('center')
    ax.spines['bottom'].set_position('center')
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_aspect('equal')

# Crear la cuadrícula del espacio de fase
Y, X = np.mgrid[-3:3:100j, -3:3:100j]

# ---------------------------------------------------------
# CASO 1: Matriz Diagonal (Ej: Nodo estable lambda=-1, mu=-2)
# A = [[-1, 0], [0, -2]]
U1 = -1 * X
V1 = -2 * Y

fig1, ax1 = plt.subplots(figsize=(3, 3))
ax1.streamplot(X, Y, U1, V1, color='blue', linewidth=1, density=1.2, arrowsize=1.2)
configurar_ejes(ax1)
plt.savefig('retrato_diagonal.pdf', bbox_inches='tight', transparent=True)
plt.close()

# ---------------------------------------------------------
# CASO 2: Matriz Defectuosa (Ej: Nodo impropio estable lambda=-1)
# A = [[-1, 1], [0, -1]]
U2 = -1 * X + 1 * Y
V2 = -1 * Y

fig2, ax2 = plt.subplots(figsize=(3, 3))
ax2.streamplot(X, Y, U2, V2, color='blue', linewidth=1, density=1.2, arrowsize=1.2)
configurar_ejes(ax2)
plt.savefig('retrato_defectuoso.pdf', bbox_inches='tight', transparent=True)
plt.close()

# ---------------------------------------------------------
# CASO 3: Matriz Compleja (Ej: Foco estable a=-0.5, b=2)
# A = [[-0.5, -2], [2, -0.5]]
U3 = -0.5 * X - 2 * Y
V3 = 2 * X - 0.5 * Y

fig3, ax3 = plt.subplots(figsize=(3, 3))
ax3.streamplot(X, Y, U3, V3, color='blue', linewidth=1, density=1.2, arrowsize=1.2)
configurar_ejes(ax3)
plt.savefig('retrato_complejo.pdf', bbox_inches='tight', transparent=True)
plt.close()

print("¡Imágenes PDF generadas con éxito!")