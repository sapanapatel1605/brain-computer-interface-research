"""
Simulate EEG‑like Signals
-------------------------

This script generates a synthetic electroencephalogram (EEG) signal composed of
several sine waves and random noise.  It can be used to experiment with
signal‑processing techniques or serve as a placeholder for real BCI data.
"""

import numpy as np
import matplotlib.pyplot as plt


def simulate_eeg(duration_sec: float = 5.0, sampling_rate: int = 250) -> np.ndarray:
    """Simulate an EEG signal with alpha and beta rhythms plus noise."""
    t = np.arange(0, duration_sec, 1 / sampling_rate)
    # Alpha rhythm (8–12 Hz) and beta rhythm (13–30 Hz)
    alpha = np.sin(2 * np.pi * 10 * t)
    beta = 0.5 * np.sin(2 * np.pi * 20 * t)
    noise = 0.3 * np.random.randn(len(t))
    return t, alpha + beta + noise


def main() -> None:
    t, signal = simulate_eeg()
    plt.figure(figsize=(10, 3))
    plt.plot(t, signal)
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude (a.u.)")
    plt.title("Simulated EEG Signal")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()