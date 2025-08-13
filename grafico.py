import matplotlib.pyplot as plt
import numpy as np


meses = ['Ene', 'Feb', 'Mar', 'Abr', 'May', 'Jun', 
         'Jul', 'Ago', 'Sep', 'Oct', 'Nov', 'Dic']
temp_2024 = [25.1, 25.2, 25.7, 26.4, 27.2, 27.9, 28.1, 28.3, 28.1, 27.5, 26.7, 25.7]
temp_promedio = [24, 24, 25, 25, 26, 27, 27, 27, 27, 26, 25, 24]

plt.figure(figsize=(12, 7), facecolor='#f8f9fa')
plt.gca().set_facecolor('#ffffff')


plt.plot(meses, temp_2024, marker='o', linewidth=2.5, markersize=6, 
         color='#e74c3c', label='2024', markerfacecolor='white', markeredgewidth=2)
plt.plot(meses, temp_promedio, marker='s', linewidth=2.5, markersize=5, 
         color='#3498db', label='Promedio Histórico', markerfacecolor='white', markeredgewidth=2)

plt.title('Temperaturas Promedio Mensuales - Santo Domingo', 
          fontsize=16, fontweight='bold', pad=20, color='#2c3e50')
plt.xlabel('Meses', fontsize=12, fontweight='bold', color='#34495e')
plt.ylabel('Temperatura (°C)', fontsize=12, fontweight='bold', color='#34495e')

plt.grid(True, alpha=0.4, linestyle='--', linewidth=0.8, color='#bdc3c7')

plt.legend(loc='upper left', frameon=True, fancybox=True, shadow=True, 
           fontsize=11, framealpha=0.95, facecolor='#ecf0f1', edgecolor='#bdc3c7')


plt.ylim(23, 29)


max_2024_idx = temp_2024.index(max(temp_2024))
min_2024_idx = temp_2024.index(min(temp_2024))

plt.annotate(f'{temp_2024[max_2024_idx]}°C', 
             (max_2024_idx, temp_2024[max_2024_idx]), 
             textcoords="offset points", xytext=(0,10), ha='center',
             fontsize=9, fontweight='bold', color='#e74c3c')

plt.annotate(f'{temp_2024[min_2024_idx]}°C', 
             (min_2024_idx, temp_2024[min_2024_idx]), 
             textcoords="offset points", xytext=(0,-15), ha='center',
             fontsize=9, fontweight='bold', color='#e74c3c')

plt.tight_layout()
plt.show()


print("\n📊 Estadísticas de Temperatura - Santo Domingo 2024")
print("="*50)
print(f"Temperatura más alta: {max(temp_2024)}°C ({meses[temp_2024.index(max(temp_2024))]})")
print(f"Temperatura más baja: {min(temp_2024)}°C ({meses[temp_2024.index(min(temp_2024))]})")
print(f"Promedio anual 2024: {np.mean(temp_2024):.1f}°C")
print(f"Promedio histórico: {np.mean(temp_promedio):.1f}°C")
print(f"Diferencia: +{np.mean(temp_2024) - np.mean(temp_promedio):.1f}°C más cálido que el promedio")