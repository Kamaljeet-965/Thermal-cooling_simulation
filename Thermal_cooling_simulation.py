"""
Thermal Cooling Simulation – Newton’s Law of Cooling
Author: Kamaljeet
Discipline: Mechanical Engineering | Heat Transfer

Description:
This project simulates the transient cooling of a solid body using
Newton’s law of cooling and a lumped capacitance approach.

The model computes temperature vs time and studies the influence of:
- Ambient temperature (boundary condition effect)
- Heat transfer coefficient (natural vs forced convection)

Physics Used:
dT/dt = -(h * A / (m * cp)) * (T - T_ambient)

Key Assumptions:
- Lumped system (Biot number < 0.1)
- Uniform internal temperature
- Constant material properties
- No internal heat generation

Applications:
- Electronics cooling
- Heat sink analysis
- Thermal system design
- Battery and motor thermal studies

Tools:
Python, NumPy, Matplotlib
"""

"""
THERMAL COOLING SIMULATION
Simulates how objects cool down using Newton's Law of Cooling
"""

import numpy as np
import matplotlib.pyplot as plt

class ThermalCoolingSimulator:

    #initializing 
    def __init__(self):
        
        print("="*60)
        print("THERMAL COOLING SIMULATION")
        print("="*60)
        print("\nUsing Newton's Law of Cooling: dT/dt = -k * (T - T_env)")
        print("Where:")
        print("  dT/dt = Rate of temperature change")
        print("  k     = Cooling coefficient")
        print("  T     = Current temperature")
        print("  T_env = Ambient temperature")
        print("="*60)
    
    #newton's law of cooling 
    def newton_cooling_law(self, T_current, T_env, k):
       
        return -k * (T_current - T_env)
    
    #analytical solution to newton's law of cooling 
    def analytical_solution(self, T_initial, T_env, k, time):
        
        return T_env + (T_initial - T_env) * np.exp(-k * time)
    

    def simulate_cooling(self, T_initial=100, T_env=25, k=0.1, time_minutes=60):
        
        # Converting time to minutes for simulation
        time_points = np.linspace(0, time_minutes, 1000)
        
        # Calculating temperature at each time point
        temperature = self.analytical_solution(T_initial, T_env, k, time_points)
        
        # Calculating cooling rate (°C per minute)
        cooling_rate = -k * (temperature - T_env)
        
        # Storing results
        results = {
            'time_minutes': time_points,
            'temperature': temperature,
            'cooling_rate': cooling_rate,
            'parameters': {
                'T_initial': T_initial,
                'T_env': T_env,
                'k': k,
                'time_minutes': time_minutes
            }
        }
        
        return results
    
    #plotting cooling curve
    def plot_cooling_curve(self, results, title="Cooling Curve"):
        
        fig, axes = plt.subplots(2, 2, figsize=(12, 8))
        
        # Plot 1: Temperature vs Time
        axes[0, 0].plot(results['time_minutes'], results['temperature'], 
                       'b-', linewidth=2, label='Temperature')
        axes[0, 0].axhline(y=results['parameters']['T_env'], color='g', 
                          linestyle='--', alpha=0.5, 
                          label=f'Ambient ({results["parameters"]["T_env"]}C)')
        axes[0, 0].set_xlabel('Time (minutes)')
        axes[0, 0].set_ylabel('Temperature (C)')
        axes[0, 0].set_title('Temperature vs Time')
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].legend()
        
        # Plot 2: Cooling Rate
        axes[0, 1].plot(results['time_minutes'], results['cooling_rate'], 
                       'r-', linewidth=2)
        axes[0, 1].set_xlabel('Time (minutes)')
        axes[0, 1].set_ylabel('Cooling Rate (C/minute)')
        axes[0, 1].set_title('Cooling Rate vs Time')
        axes[0, 1].grid(True, alpha=0.3)
        
        # Plot 3: Semi-log plot
        temp_diff = results['temperature'] - results['parameters']['T_env']
        axes[1, 0].plot(results['time_minutes'], temp_diff, 'purple', linewidth=2)
        axes[1, 0].set_yscale('log')
        axes[1, 0].set_xlabel('Time (minutes)')
        axes[1, 0].set_ylabel('Temperature Difference (log scale)')
        axes[1, 0].set_title('Exponential Decay (Log scale)')
        axes[1, 0].grid(True, alpha=0.3)
        
        # Plot 4: Temperature difference
        axes[1, 1].plot(results['time_minutes'], temp_diff, 'orange', linewidth=2)
        axes[1, 1].set_xlabel('Time (minutes)')
        axes[1, 1].set_ylabel('Temperature Difference (C)')
        axes[1, 1].set_title('Temperature Above Ambient')
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.suptitle(title, fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.show()
        
        # Print cooling information
        self.print_cooling_info(results)
    
    #printing cooling info 
    def print_cooling_info(self, results):
        
        print("\n" + "-"*60)
        print("COOLING ANALYSIS")
        print("-"*60)
        print(f"Initial Temperature: {results['parameters']['T_initial']}C")
        print(f"Ambient Temperature: {results['parameters']['T_env']}C")
        print(f"Cooling Coefficient (k): {results['parameters']['k']:.4f}")
        
        # Calculating half-cooling time
        t_half = np.log(2) / results['parameters']['k']
        print(f"Half-cooling time: {t_half:.1f} minutes")
        
        # Final temperature
        final_temp = results['temperature'][-1]
        print(f"Final temperature after {results['parameters']['time_minutes']} minutes: {final_temp:.1f}C")
        print("-"*60)
    
    #comparing cooling for different temperatures
    def compare_materials(self):
        
        print("\n" + "="*60)
        print("COMPARING DIFFERENT MATERIALS")
        print("="*60)
        
        # Different materials with different k values
        materials = {
            'Metal Cup (fast cooling)': 0.15,
            'Ceramic Mug (medium)': 0.08,
            'Plastic Cup (slow)': 0.05,
            'Thermos Flask (insulated)': 0.01,
        }
        
        # Common parameters
        T_initial = 95  # Hot coffee
        T_env = 25      # Room temperature
        time_minutes = 120  # 2 hours
        
        plt.figure(figsize=(10, 6))
        
        for material, k in materials.items():
            results = self.simulate_cooling(T_initial, T_env, k, time_minutes)
            plt.plot(results['time_minutes'], results['temperature'], 
                    linewidth=2, label=f'{material} (k={k})')
        
        # Add drinking temperature line
        plt.axhline(y=60, color='r', linestyle='--', alpha=0.5, label='Drinking temp (60C)')
        plt.axhline(y=T_env, color='g', linestyle='--', alpha=0.5, label=f'Room temp ({T_env}C)')
        
        plt.xlabel('Time (minutes)')
        plt.ylabel('Temperature (C)')
        plt.title('Cooling Comparison: Different Materials')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()
    
    #comparing cooling in different environment
    def compare_ambient_temps(self):
       
        print("\n" + "="*60)
        print("COMPARING DIFFERENT AMBIENT TEMPERATURES")
        print("="*60)
        
        environments = {
            'Refrigerator (4C)': 4,
            'Air Conditioned (20C)': 20,
            'Room Temperature (25C)': 25,
            'Hot Day (35C)': 35,
        }
        
        # Common parameters
        T_initial = 90
        k = 0.1
        time_minutes = 90
        
        plt.figure(figsize=(10, 6))
        
        for env_name, T_env in environments.items():
            results = self.simulate_cooling(T_initial, T_env, k, time_minutes)
            plt.plot(results['time_minutes'], results['temperature'], 
                    linewidth=2, label=env_name)
        
        plt.xlabel('Time (minutes)')
        plt.ylabel('Temperature (C)')
        plt.title('Effect of Ambient Temperature on Cooling')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()
    
    #different cooling coefficients
    def cooling_coefficient_effect(self):
        
        print("\n" + "="*60)
        print("EFFECT OF COOLING COEFFICIENT (k)")
        print("="*60)
        
        k_values = [0.02, 0.05, 0.1, 0.2, 0.4]
        T_initial = 100
        T_env = 25
        time_minutes = 120
        
        fig, axes = plt.subplots(1, 2, figsize=(12, 5))
        
        for k in k_values:
            results = self.simulate_cooling(T_initial, T_env, k, time_minutes)
            
            axes[0].plot(results['time_minutes'], results['temperature'], 
                        linewidth=2, label=f'k={k}')
            axes[1].plot(results['time_minutes'], results['cooling_rate'], 
                        linewidth=2, label=f'k={k}')
        
        axes[0].set_xlabel('Time (minutes)')
        axes[0].set_ylabel('Temperature (C)')
        axes[0].set_title('Temperature vs Time')
        axes[0].legend()
        axes[0].grid(True, alpha=0.3)
        
        axes[1].set_xlabel('Time (minutes)')
        axes[1].set_ylabel('Cooling Rate (C/minute)')
        axes[1].set_title('Cooling Rate vs Time')
        axes[1].legend()
        axes[1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()


def main():
    
    # Creating simulator
    simulator = ThermalCoolingSimulator()
    
    # Example 1: Basic cooling curve
    print("\n1. BASIC COOLING CURVE")
    print("-"*40)
    print("\nSimulating cooling of hot water (100C) in room temperature (25C)...")
    
    results = simulator.simulate_cooling(
        T_initial=100,    # Hot water
        T_env=25,         # Room temperature
        k=0.1,            # Moderate cooling
        time_minutes=60   
    )
    
    simulator.plot_cooling_curve(results, "Basic Cooling: Hot Water Cooling Down")
    
    # Example 2: Comparing different materials
    simulator.compare_materials()
    
    # Example 3: Comparing different ambient temperatures
    simulator.compare_ambient_temps()
    
    # Example 4: Effect of cooling coefficient
    simulator.cooling_coefficient_effect()
    
    # Final summary
    print("\n" + "="*70)
    print("KEY INSIGHTS FROM NEWTON'S LAW OF COOLING:")
    print("="*70)
    print("\n1. Cooling is exponential")
    print("2. Bigger temperature difference = faster cooling")
    print("3. Never reaches ambient exactly")
    print("4. Half-cooling time = ln(2)/k")
    print("\n" + "="*70)
    print("Simulation Complete!")
    print("="*70)


# Run the simulation
if __name__ == "__main__":
    main()