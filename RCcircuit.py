"""
RC Circuit Response Simulation
-------------------------------
This module simulates and visualizes the response of an RC (Resistor-Capacitor) 
circuit to a sinusoidal input signal using SciPy and Matplotlib.

The RC circuit acts as a low-pass filter, attenuating high-frequency components
and introducing phase shift between input and output signals.

Key Concepts:
- Transfer function: H(s) = 1 / (RC*s + 1)
- Cutoff frequency: f_c = 1 / (2*pi*RC)
- Phase shift: φ = -arctan(2*pi*f*RC)
- Gain at frequency f: |H(jω)| = 1 / sqrt(1 + (2*pi*f*RC)^2)

Hardware Context:
- R = 1 kΩ, C = 1 μF
- Cutoff frequency: f_c ≈ 159.15 Hz
- At 100 Hz, the signal is attenuated and phase-shifted
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal
from scipy.signal import TransferFunction, lsim, bode
from typing import Tuple, Optional


class RC_Circuit:
    """
    A class to model and analyze RC circuits.
    
    This class handles:
    - Transfer function calculations
    - Time domain simulation
    - Frequency response analysis
    - Visualization of input/output signals
    """
    
    def __init__(self, R: float = 1e3, C: float = 1e-6, 
                 input_freq: float = 100, amplitude: float = 1.0):
        """
        Initialize the RC circuit with specified parameters.
        
        Args:
            R: Resistance in ohms (default: 1 kΩ)
            C: Capacitance in farads (default: 1 μF)
            input_freq: Input signal frequency in Hz (default: 100 Hz)
            amplitude: Input signal amplitude in volts (default: 1 V)
        """
        self.R = R
        self.C = C
        self.f = input_freq
        self.A = amplitude
        
        # Calculate time constant
        self.tau = R * C
        
        # Calculate cutoff frequency
        self.f_c = 1 / (2 * np.pi * self.tau)
        
        # Create transfer function: H(s) = 1 / (RC*s + 1)
        self.tf = TransferFunction([1], [R * C, 1])
        
        print(f"RC Circuit Parameters:")
        print(f"  R = {R/1e3:.1f} kΩ")
        print(f"  C = {C*1e6:.1f} μF")
        print(f"  τ = {self.tau*1e3:.2f} ms")
        print(f"  f_c = {self.f_c:.2f} Hz")
        print(f"  Input frequency: {input_freq} Hz")
        print(f"  Input amplitude: {amplitude:.1f} V")
        
        # Calculate theoretical response at input frequency
        omega = 2 * np.pi * input_freq
        gain = 1 / np.sqrt(1 + (omega * self.tau)**2)
        phase_shift = -np.arctan(omega * self.tau)
        self.theoretical_gain = gain
        self.theoretical_phase = phase_shift * 180 / np.pi
        
        print(f"\nTheoretical Response at {input_freq} Hz:")
        print(f"  Gain: {gain:.3f} ({gain*100:.1f}%)")
        print(f"  Phase: {self.theoretical_phase:.1f}°")
    
    def simulate_time_response(self, num_points: int = 1000) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Simulate the circuit's time domain response to a sinusoidal input.
        
        Args:
            num_points: Number of simulation points
            
        Returns:
            Tuple of (time, input_signal, output_signal)
        """
        # Generate time vector (one period of the input signal)
        t = np.linspace(0, 1/self.f, num_points)
        
        # Generate sinusoidal input
        u = self.A * np.sin(2 * np.pi * self.f * t)
        
        # Simulate circuit response
        _, y, _ = lsim(self.tf, u, t)
        
        return t, u, y
    
    def simulate_multiple_periods(self, num_periods: int = 3, 
                                  points_per_period: int = 1000) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Simulate response over multiple periods to show steady-state behavior.
        
        Args:
            num_periods: Number of cycles to simulate
            points_per_period: Points per period
            
        Returns:
            Tuple of (time, input_signal, output_signal)
        """
        t_total = num_periods / self.f
        t = np.linspace(0, t_total, num_periods * points_per_period)
        u = self.A * np.sin(2 * np.pi * self.f * t)
        _, y, _ = lsim(self.tf, u, t)
        return t, u, y
    
    def analyze_frequency_response(self, f_start: float = 1, f_end: float = 10000, 
                                   num_points: int = 1000) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Calculate the frequency response of the RC circuit.
        
        Args:
            f_start: Starting frequency in Hz
            f_end: Ending frequency in Hz
            num_points: Number of frequency points
            
        Returns:
            Tuple of (frequencies, magnitude_db, phase_deg)
        """
        # Generate frequency range
        w = np.logspace(np.log10(2*np.pi*f_start), np.log10(2*np.pi*f_end), num_points)
        
        # Calculate frequency response
        w, mag, phase = bode(self.tf, w)
        
        # Convert angular frequency back to Hz
        f = w / (2 * np.pi)
        
        return f, mag, phase
    
    def plot_time_response(self, t: np.ndarray, u: np.ndarray, y: np.ndarray,
                           figsize: Tuple[int, int] = (12, 6),
                           title: str = "RC Circuit Response to Sinusoidal Input"):
        """
        Plot the input and output waveforms.
        
        Args:
            t: Time array
            u: Input signal
            y: Output signal
            figsize: Figure size
            title: Plot title
        """
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=figsize, sharex=True)
        
        # Input waveform
        ax1.plot(t * 1000, u, 'b-', linewidth=2, label='Input')
        ax1.axhline(y=0, color='gray', linestyle='--', alpha=0.3)
        ax1.set_ylabel('Voltage (V)')
        ax1.set_title('Input Signal')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        
        # Output waveform
        ax2.plot(t * 1000, y, 'r-', linewidth=2, label='Output')
        ax2.axhline(y=0, color='gray', linestyle='--', alpha=0.3)
        
        # Add labels for amplitude and phase shift
        if len(y) > 0:
            # Peak-to-peak output
            y_pp = np.ptp(y)
            u_pp = np.ptp(u)
            if u_pp > 0:
                gain = y_pp / u_pp
                ax2.text(0.02, 0.95, f"Gain: {gain:.3f}", 
                        transform=ax2.transAxes, fontsize=10,
                        verticalalignment='top')
            
            # Phase shift visualization
            # Find peak of output
            idx_peak = np.argmax(np.abs(y))
            if idx_peak > 10 and idx_peak < len(y) - 10:
                # Find where input crosses zero near output peak
                for i in range(idx_peak, -1, -1):
                    if u[i] < 0 and u[i-1] >= 0:
                        zero_cross = i
                        phase_shift = (zero_cross / len(t)) * 360
                        ax2.text(0.02, 0.85, f"Phase: {phase_shift:.1f}°", 
                                transform=ax2.transAxes, fontsize=10,
                                verticalalignment='top')
                        break
        
        ax2.set_xlabel('Time (ms)')
        ax2.set_ylabel('Voltage (V)')
        ax2.set_title('Output Signal')
        ax2.grid(True, alpha=0.3)
        ax2.legend()
        
        # Common title
        fig.suptitle(title, fontsize=14, fontweight='bold')
        fig.tight_layout()
        
        return fig, (ax1, ax2)
    
    def plot_frequency_response(self, f: np.ndarray, mag: np.ndarray, phase: np.ndarray,
                               figsize: Tuple[int, int] = (10, 8)):
        """
        Plot the Bode plot of the RC circuit.
        
        Args:
            f: Frequency array
            mag: Magnitude in dB
            phase: Phase in degrees
            figsize: Figure size
        """
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=figsize)
        
        # Magnitude plot
        ax1.semilogx(f, mag, 'b-', linewidth=2)
        ax1.axhline(y=-3, color='r', linestyle='--', alpha=0.5, 
                   label='-3 dB point')
        ax1.axvline(x=self.f_c, color='g', linestyle='--', alpha=0.5,
                   label=f'f_c = {self.f_c:.1f} Hz')
        ax1.set_ylabel('Magnitude (dB)')
        ax1.set_title('Bode Plot - Magnitude')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        
        # Phase plot
        ax2.semilogx(f, phase, 'r-', linewidth=2)
        ax2.axhline(y=-45, color='orange', linestyle='--', alpha=0.5,
                   label='-45°')
        ax2.axvline(x=self.f_c, color='g', linestyle='--', alpha=0.5)
        ax2.set_xlabel('Frequency (Hz)')
        ax2.set_ylabel('Phase (degrees)')
        ax2.set_title('Bode Plot - Phase')
        ax2.grid(True, alpha=0.3)
        ax2.legend()
        
        # Add annotations
        if self.f < f[-1] and self.f > f[0]:
            # Mark input frequency on plots
            idx = np.argmin(np.abs(f - self.f))
            ax1.axvline(x=self.f, color='purple', linestyle=':', alpha=0.7,
                       label=f'Input f = {self.f} Hz')
            ax1.plot(self.f, mag[idx], 'ko', markersize=8)
            ax2.axvline(x=self.f, color='purple', linestyle=':', alpha=0.7)
            ax2.plot(self.f, phase[idx], 'ko', markersize=8)
            ax1.legend()
            ax2.legend()
        
        fig.suptitle('Frequency Response of RC Circuit', fontsize=14, fontweight='bold')
        fig.tight_layout()
        
        return fig, (ax1, ax2)
    
    def analyze_step_response(self, duration: float = 0.02, num_points: int = 1000) -> Tuple[np.ndarray, np.ndarray]:
        """
        Analyze the step response of the RC circuit.
        
        Args:
            duration: Simulation duration in seconds
            num_points: Number of simulation points
            
        Returns:
            Tuple of (time, response)
        """
        t = np.linspace(0, duration, num_points)
        u = np.ones_like(t)
        _, y, _ = lsim(self.tf, u, t)
        return t, y
    
    def plot_step_response(self, t: np.ndarray, y: np.ndarray,
                          figsize: Tuple[int, int] = (10, 6)):
        """
        Plot the step response.
        
        Args:
            t: Time array
            y: Response array
            figsize: Figure size
        """
        fig, ax = plt.subplots(figsize=figsize)
        
        ax.plot(t * 1000, y, 'b-', linewidth=2)
        
        # Add markers for time constant
        idx_63 = np.argmin(np.abs(y - 0.632))
        if idx_63 < len(t):
            ax.plot(t[idx_63] * 1000, y[idx_63], 'ro', markersize=8,
                   label=f'τ = {t[idx_63]*1000:.2f} ms')
            ax.axvline(x=t[idx_63] * 1000, color='r', linestyle='--', alpha=0.5)
        
        ax.set_xlabel('Time (ms)')
        ax.set_ylabel('Voltage (V)')
        ax.set_title('Step Response of RC Circuit')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        # Theoretical settling time (5τ)
        settling_time = 5 * self.tau * 1000
        ax.axvline(x=settling_time, color='g', linestyle='--', alpha=0.3,
                  label=f'Settling (5τ) = {settling_time:.2f} ms')
        ax.legend()
        
        fig.tight_layout()
        return fig, ax


def main():
    """
    Main function to run the RC circuit simulation and analysis.
    """
    print("="*70)
    print("RC CIRCUIT SIMULATION AND ANALYSIS")
    print("="*70)
    
    # Create RC circuit instance
    circuit = RC_Circuit(R=1e3, C=1e-6, input_freq=100, amplitude=1.0)
    
    # 1. Simulate time response
    print("\n" + "-"*50)
    print("SIMULATING TIME RESPONSE")
    print("-"*50)
    
    t, u, y = circuit.simulate_time_response()
    circuit.plot_time_response(t, u, y, title="RC Circuit Response (Single Period)")
    plt.show()
    
    # 2. Simulate multiple periods to see steady state
    print("\n" + "-"*50)
    print("SIMULATING MULTIPLE PERIODS")
    print("-"*50)
    
    t_multi, u_multi, y_multi = circuit.simulate_multiple_periods(num_periods=3)
    circuit.plot_time_response(t_multi, u_multi, y_multi, 
                               title="RC Circuit Response (Steady State)")
    plt.show()
    
    # 3. Analyze frequency response (Bode plot)
    print("\n" + "-"*50)
    print("ANALYZING FREQUENCY RESPONSE")
    print("-"*50)
    
    f, mag, phase = circuit.analyze_frequency_response(f_start=1, f_end=10000)
    circuit.plot_frequency_response(f, mag, phase)
    plt.show()
    
    # 4. Analyze step response
    print("\n" + "-"*50)
    print("ANALYZING STEP RESPONSE")
    print("-"*50)
    
    t_step, y_step = circuit.analyze_step_response(duration=0.02)
    circuit.plot_step_response(t_step, y_step)
    plt.show()
    
    # 5. Compare different frequencies
    print("\n" + "-"*50)
    print("COMPARING DIFFERENT FREQUENCIES")
    print("-"*50)
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    frequencies = [10, 50, 100, 500, 1000]
    colors = ['blue', 'green', 'red', 'purple', 'orange']
    
    for f_test, color in zip(frequencies, colors):
        # Create a temporary circuit with different frequency
        temp_circuit = RC_Circuit(R=1e3, C=1e-6, input_freq=f_test, amplitude=1.0)
        t_temp, u_temp, y_temp = temp_circuit.simulate_time_response()
        
        # Normalize time to one period
        t_norm = t_temp * temp_circuit.f
        
        ax.plot(t_norm, y_temp, color=color, linewidth=2,
               label=f'f = {f_test} Hz (f/f_c = {f_test/temp_circuit.f_c:.2f})')
    
    ax.set_xlabel('Normalized Time (periods)')
    ax.set_ylabel('Output Voltage (V)')
    ax.set_title('RC Circuit Response at Different Frequencies')
    ax.grid(True, alpha=0.3)
    ax.legend()
    plt.show()
    
    # Summary
    print("\n" + "="*70)
    print("SUMMARY")
    print("="*70)
    print(f"""
    RC Circuit Analysis Results:
    ┌────────────────────────────────────────────────────────────┐
    │ Parameter          │ Value                                 │
    ├────────────────────────────────────────────────────────────┤
    │ Resistance (R)     │ {circuit.R/1e3:.1f} kΩ                │
    │ Capacitance (C)    │ {circuit.C*1e6:.1f} μF                │
    │ Time Constant (τ)  │ {circuit.tau*1e3:.2f} ms              │
    │ Cutoff Frequency   │ {circuit.f_c:.2f} Hz                  │
    │ Input Frequency    │ {circuit.f} Hz                        │
    │ Theoretical Gain   │ {circuit.theoretical_gain:.3f}        │
    │ Phase Shift        │ {circuit.theoretical_phase:.1f}°      │
    └────────────────────────────────────────────────────────────┘
    
    Observations:
    • The RC circuit acts as a low-pass filter
    • At the cutoff frequency, gain is -3 dB (0.707)
    • The phase shift varies from 0° at DC to -90° at high frequencies
    • The time constant τ determines both transient and frequency response
    """)
    
    return circuit


if __name__ == "__main__":
    # Create output directory for plots if needed
    import os
    if not os.path.exists('plots'):
        os.makedirs('plots')
    
    # Run the simulation
    circuit = main()