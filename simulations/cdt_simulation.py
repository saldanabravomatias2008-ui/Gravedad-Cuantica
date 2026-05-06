import numpy as np
import matplotlib.pyplot as plt

class CDTSimulation2D:
    """
    Simulación de Triangulaciones Dinámicas Causales (CDT) en 1+1 dimensiones.
    Este componente modela la base de flujo causal de la teoría MFCG.
    """
    def __init__(self, time_slices=50, total_triangles=1000, G=1.0, Lambda=0.1):
        self.T = time_slices
        self.N = total_triangles
        self.G = G
        self.Lambda = Lambda
        # Inicialización: volumen uniforme por rodaja de tiempo
        self.volumes = np.full(self.T, self.N // self.T)
        
    def action(self, volumes):
        """
        Acción de Regge para 2D CDT.
        S = Lambda * Sum(V_t) + G * Sum((V_{t+1} - V_t)^2 / (V_{t+1} + V_t))
        """
        v = volumes
        v_next = np.roll(v, -1)
        kinetic = self.G * np.sum((v_next - v)**2 / (v_next + v + 1e-9))
        potential = self.Lambda * np.sum(v)
        return kinetic + potential

    def run_mcmc(self, steps=10000):
        """
        Algoritmo de Metrópolis-Hastings para muestrear configuraciones de geometría.
        """
        current_action = self.action(self.volumes)
        
        for _ in range(steps):
            # Proponer un cambio: mover una unidad de volumen de una rodaja a otra
            t1, t2 = np.random.randint(0, self.T, 2)
            if self.volumes[t1] > 1:
                new_volumes = self.volumes.copy()
                new_volumes[t1] -= 1
                new_volumes[t2] += 1
                
                new_action = self.action(new_volumes)
                delta_s = new_action - current_action
                
                # Aceptación de Metrópolis
                if delta_s < 0 or np.random.rand() < np.exp(-delta_s):
                    self.volumes = new_volumes
                    current_action = new_action
                    
    def plot_results(self):
        plt.figure(figsize=(10, 6))
        plt.plot(self.volumes, 'o-', label='Volumen Cuántico')
        plt.xlabel('Rodaja de Tiempo (t)')
        plt.ylabel('Volumen Espacial (N_t)')
        plt.title('Emergencia del Espacio-Tiempo en 2D CDT')
        plt.grid(True)
        plt.legend()
        plt.show()

if __name__ == "__main__":
    sim = CDTSimulation2D(time_slices=40, total_triangles=800, G=2.0, Lambda=0.01)
    print("Iniciando simulación MCMC de Gravedad Cuántica...")
    sim.run_mcmc(steps=50000)
    print("Simulación completada.")
    # sim.plot_results() # Desactivado para ejecución en servidor, pero listo para el usuario
