import numpy as np
import matplotlib.pyplot as plt

def hawking_temperature_corrected(mass, l_p=1.6e-35):
    """
    Calcula la temperatura de Hawking con correcciones de Gravedad Cuántica.
    T = hbar * c^3 / (8 * pi * G * M * k_B) * (1 + gamma * (l_p/R_s)^2)
    """
    G = 6.674e-11
    hbar = 1.054e-34
    c = 3e8
    kb = 1.38e-23
    
    rs = 2 * G * mass / c**2
    t_classical = (hbar * c**3) / (8 * np.pi * G * mass * kb)
    
    # Corrección por discretización del área
    correction = 1 + (l_p / (rs + 1e-60))**2
    return t_classical * correction

def cmb_power_spectrum_bounce(k, l_p=1.6e-35):
    """
    Modelo simplificado de fluctuaciones primordiales con un Big Bounce.
    P(k) = A * k^(n-1) * [1 + sin(k * l_p)]
    """
    a = 1.0
    n = 0.96
    base_spectrum = a * k**(n-1)
    # Las oscilaciones a escala de Planck son una firma del rebote cuántico
    bounce_modulation = 1 + 0.05 * np.sin(k * l_p * 1e30) 
    return base_spectrum * bounce_modulation

def liv_time_delay(energy_gev, distance_mpc, xi=1.0):
    """
    Calcula el retraso temporal esperado para fotones de alta energía
    debido a la estructura discreta de la Matriz de Flujo (LIV).
    """
    e_planck = 1.22e19 # GeV
    c = 3e8
    # Convertir distancia a metros
    distance_m = distance_mpc * 3.086e22
    
    # Delta_t = xi * (E/E_p) * (L/c)
    delay = xi * (energy_gev / e_planck) * (distance_m / c)
    return delay

def gw_echo_frequency(mass_bh_solar):
    """
    Predice la frecuencia de los ecos de ondas gravitacionales
    basado en el radio de Schwarzschild y el gap de área de la MFCG.
    """
    g = 6.674e-11
    c = 3e8
    m_sun = 1.989e30
    m = mass_bh_solar * m_sun
    rs = 2 * g * m / c**2
    
    # El eco ocurre debido a la reflexión en la estructura Planckiana sobre el horizonte
    # Delta_t_echo ~ rs / c * log(rs / l_p)
    l_p = 1.6e-35
    dt = (rs / c) * np.log(rs / l_p)
    return 1/dt

if __name__ == "__main__":
    # --- PRUEBAS DE COMPROBACIÓN ACTUAL ---
    
    # 1. Retraso en GRB (Ejemplo: GRB distantes a 1000 Mpc con fotones de 10 TeV)
    delay = liv_time_delay(10000, 1000)
    print(f"Retraso temporal LIV (10 TeV, 1Gpc): {delay:.2e} segundos")
    
    # 2. Frecuencia de Ecos para un Agujero Negro de 30 masas solares (LIGO)
    freq = gw_echo_frequency(30)
    print(f"Frecuencia esperada de ecos (30 M_sun): {freq:.2f} Hz")
