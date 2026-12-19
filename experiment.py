from circuits import create_surface_code
from decoder import create_decoder, decode_data
from metrics import logical_error_rate
from sampler import generate_data


def run_practice(distance=3, rounds=3, noise=0.01, shots=100):
    """Run a small decoder practice trial and return its logical error rate."""
    if shots <= 0:
        raise ValueError("shots must be positive")

    circuit = create_surface_code(distance, rounds, noise)
    detectors, observables = generate_data(circuit, shots)
    decoder = create_decoder(circuit)
    predictions = decode_data(decoder, detectors)
    return logical_error_rate(predictions, observables)


if __name__ == "__main__":
    rate = run_practice()
    print(f"Practice logical error rate (not a benchmark): {rate:.3f}")
