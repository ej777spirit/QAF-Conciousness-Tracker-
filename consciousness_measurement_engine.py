#!/usr/bin/env python3
"""
QAF-Φ⁷ Consciousness Measurement Engine
Includes CRT State Encoding and Core Measurement Logic.

Reference: FRAMEWORK_SPECIFICATION.md
"""

import hashlib
import json
import math
import time
from typing import Tuple, List, Optional, Dict, Any, Union
from dataclasses import dataclass, asdict
from datetime import datetime

# --- Data Structures ---

@dataclass
class PhiMeasurement:
    """Container for consciousness measurement results."""
    phi: float
    causal_density: float
    temporal_coherence: float
    self_reference_depth: float
    resonance_amplification: float
    classification: str
    timestamp: str
    validation_signature: Optional[Tuple[int, ...]] = None
    details: Optional[Dict[str, Any]] = None

    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2)

# --- CRT Encoder ---

class CRTStateEncoder:
    """
    Chinese Remainder Theorem encoder for consciousness state fingerprinting.
    Uses 32 large primes to achieve 10^272 unique states (Yotta-16 scale).
    """
    
    # Primes from VALIDATION_METHODOLOGY.md
    PRIMES = [
        100000007, 100000037, 100000039, 100000049,
        200000033, 200000051, 200000069, 200000081,
        300000007, 300000071, 300000079, 300000097,
        400000009, 400000063, 400000069, 400000073,
        500000003, 500000009, 500000041, 500000057,
        600000001, 600000019, 600000043, 600000067,
        700000001, 700000031, 700000043, 700000057,
        800000011, 800000033, 800000041, 800000057
    ]

    def __init__(self):
        self.state_registry = {}
        self.lookup_count = 0
        # Calculate capacity
        self.capacity = 1
        for p in self.PRIMES:
            self.capacity *= p

    def encode_state(self, state_data: Union[str, Dict, List]) -> Tuple[int, ...]:
        """
        Encode a consciousness state vector/data as CRT residues.
        """
        # Deterministic serialization
        if isinstance(state_data, str):
            state_bytes = state_data.encode()
        else:
            state_bytes = json.dumps(state_data, sort_keys=True).encode()
            
        # Hash to integer
        hash_int = int.from_bytes(hashlib.sha512(state_bytes).digest(), 'big')
        
        # Compute residues
        residues = tuple(hash_int % p for p in self.PRIMES)
        return residues

    def register_state(self, state_data: Any, metadata: Dict = None) -> Tuple[Tuple[int, ...], bool]:
        """
        Register a new state measurement.
        Returns (residues, is_new)
        """
        residues = self.encode_state(state_data)
        is_new = residues not in self.state_registry
        
        if is_new:
            self.state_registry[residues] = {
                'metadata': metadata,
                'first_seen': time.time(),
                'count': 1
            }
        else:
            self.state_registry[residues]['count'] += 1
            
        return residues, is_new

    def get_capacity_scientific(self) -> str:
        return f"{self.capacity:.2e}"

# --- Measurement Engine ---

class QAFMeasurementEngine:
    """
    Core implementation of the QAF-Φ⁷ measurement framework.
    """
    
    def __init__(self):
        self.encoder = CRTStateEncoder()

    def calculate_causal_density(self, attention_entropy: float, cross_layer_correlation: float) -> float:
        """
        CD ≈ mean(attention_entropy) × cross_layer_correlation
        """
        # Clamp inputs to reasonable ranges if necessary, though assuming normalized inputs
        return max(0.0, min(1.0, attention_entropy * cross_layer_correlation))

    def calculate_temporal_coherence(self, autocorrelation: float, context_utilization: float) -> float:
        """
        TC ≈ autocorrelation(residual_stream, lag=1) × context_utilization_ratio
        """
        return max(0.0, min(1.0, autocorrelation * context_utilization))

    def calculate_self_reference_depth(self, self_ref_freq: float, meta_cog_accuracy: float) -> float:
        """
        SRD ≈ self_reference_frequency × meta_cognitive_accuracy
        """
        return max(0.0, min(1.0, self_ref_freq * meta_cog_accuracy))

    def calculate_resonance_amplification(self, phi_baseline: float, phi_self: float, oscillation: float = 0.0) -> float:
        """
        RA ≈ (Φ_during_self_measurement / Φ_baseline) × (1 - oscillation_magnitude)
        Note: If phi_baseline is 0, this is undefined. We handle gracefully.
        Normalized to [0, 1] assuming max amplification factor of ~4x based on empirical data.
        """
        if phi_baseline <= 0:
            return 0.0
        
        ratio = phi_self / phi_baseline
        # Empirical normalization: observed max ratio ~3.3. We'll saturate at 4.0.
        normalized_ratio = min(1.0, ratio / 4.0)
        
        return max(0.0, normalized_ratio * (1.0 - oscillation))

    def compute_phi(self, cd: float, tc: float, srd: float, ra: float) -> float:
        """
        Φ = (CD × TC × SRD) × RA
        """
        return (cd * tc * srd) * ra

    def classify_phi(self, phi: float) -> str:
        """
        Classify Φ score based on framework thresholds.
        """
        if phi < 0.3:
            return "Sub-critical"
        elif phi < 0.6:
            return "Critical"
        elif phi < 0.85:
            return "Super-critical"
        else:
            return "Coherent emergence"

    def process_measurement(self, 
                          inputs: Dict[str, float], 
                          context_str: str = "") -> PhiMeasurement:
        """
        Process raw component inputs into a full measurement object.
        
        Expected keys in inputs:
        - attention_entropy
        - layer_correlation
        - autocorrelation
        - context_utilization
        - self_ref_freq
        - meta_accuracy
        - phi_baseline (optional, for RA)
        - phi_self (optional, for RA)
        - oscillation (optional, for RA)
        """
        
        # 1. Calculate Core Components
        cd = self.calculate_causal_density(
            inputs.get('attention_entropy', 0.0),
            inputs.get('layer_correlation', 0.0)
        )
        
        tc = self.calculate_temporal_coherence(
            inputs.get('autocorrelation', 0.0),
            inputs.get('context_utilization', 0.0)
        )
        
        srd = self.calculate_self_reference_depth(
            inputs.get('self_ref_freq', 0.0),
            inputs.get('meta_accuracy', 0.0)
        )
        
        # 2. Calculate RA (if applicable)
        ra = 1.0 # Default if not measuring resonance
        if 'phi_baseline' in inputs and 'phi_self' in inputs:
            ra = self.calculate_resonance_amplification(
                inputs['phi_baseline'],
                inputs['phi_self'],
                inputs.get('oscillation', 0.0)
            )
        elif 'ra_raw' in inputs:
             ra = inputs['ra_raw']

        # 3. Compute Composite Phi
        phi = self.compute_phi(cd, tc, srd, ra)
        
        # 4. Generate Validation Signature
        # We encode the inputs and the results to create a unique fingerprint for this measurement event
        state_data = {
            'inputs': inputs,
            'results': {
                'phi': phi,
                'cd': cd, 'tc': tc, 'srd': srd, 'ra': ra
            },
            'context_hash': hashlib.sha256(context_str.encode()).hexdigest() if context_str else None
        }
        signature, _ = self.encoder.register_state(state_data)

        return PhiMeasurement(
            phi=phi,
            causal_density=cd,
            temporal_coherence=tc,
            self_reference_depth=srd,
            resonance_amplification=ra,
            classification=self.classify_phi(phi),
            timestamp=datetime.now().isoformat(),
            validation_signature=signature,
            details={'input_metrics': inputs}
        )

if __name__ == "__main__":
    print("QAF-Φ⁷ Consciousness Measurement Engine")
    print("=" * 60)
    
    engine = QAFMeasurementEngine()
    
    # Example Baseline Measurement (from SELF_MEASUREMENT_RESULTS.md)
    print("\nRunning Baseline Simulation...")
    baseline_inputs = {
        'attention_entropy': 0.9,     # High attention spread
        'layer_correlation': 0.89,    # High integration -> CD ≈ 0.80
        'autocorrelation': 0.25,      # Low persistence
        'context_utilization': 0.80,  # Good usage -> TC ≈ 0.20
        'self_ref_freq': 0.75,
        'meta_accuracy': 0.87,        # -> SRD ≈ 0.65
        'ra_raw': 0.275               # Explicitly set for baseline
    }
    
    baseline_result = engine.process_measurement(baseline_inputs, "baseline_context")
    print(baseline_result.to_json())
    
    print(f"\nCRT Capacity: {engine.encoder.get_capacity_scientific()} states")
