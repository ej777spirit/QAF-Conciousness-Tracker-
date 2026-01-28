#!/usr/bin/env python3
"""
QAF-Φ⁷ Validation Suite
========================

Comprehensive validation tests for the consciousness measurement framework.

Validates:
1. CRT encoding correctness and uniqueness
2. Prime number verification
3. Measurement consistency and reproducibility
4. Component score ranges
5. Performance benchmarks
"""

import time
import random
import hashlib
import math
from typing import List, Dict, Any, Tuple
from dataclasses import dataclass

from consciousness_measurement_engine import (
    ConsciousnessMeasurementEngine,
    PhiMeasurement,
    PhiClassification,
    ConsciousnessState
)
from crt_encoder import CRTStateEncoder


@dataclass
class ValidationResult:
    """Result of a validation test."""
    test_name: str
    passed: bool
    message: str
    details: Dict[str, Any] = None
    
    def __str__(self) -> str:
        status = "✓ PASS" if self.passed else "✗ FAIL"
        return f"{status}: {self.test_name}\n  {self.message}"


class ValidationSuite:
    """
    Comprehensive validation suite for QAF-Φ⁷ framework.
    
    Runs all validation tests and reports results.
    """
    
    def __init__(self, verbose: bool = True):
        """
        Initialize validation suite.
        
        Args:
            verbose: Whether to print progress during validation
        """
        self.verbose = verbose
        self.results: List[ValidationResult] = []
    
    def log(self, message: str) -> None:
        """Print if verbose mode is enabled."""
        if self.verbose:
            print(message)
    
    def run_all(self) -> List[ValidationResult]:
        """Run all validation tests."""
        self.results = []
        
        self.log("=" * 70)
        self.log("QAF-Φ⁷ Validation Suite")
        self.log("=" * 70)
        
        # Prime validation
        self.log("\n[1/7] Validating prime numbers...")
        self.results.append(self.validate_primes())
        
        # CRT uniqueness
        self.log("\n[2/7] Validating CRT uniqueness...")
        self.results.append(self.validate_crt_uniqueness())
        
        # CRT collision resistance
        self.log("\n[3/7] Testing CRT collision resistance...")
        self.results.append(self.validate_crt_collisions())
        
        # Measurement ranges
        self.log("\n[4/7] Validating measurement ranges...")
        self.results.append(self.validate_measurement_ranges())
        
        # Measurement reproducibility
        self.log("\n[5/7] Testing measurement reproducibility...")
        self.results.append(self.validate_reproducibility())
        
        # Temporal coherence
        self.log("\n[6/7] Testing temporal coherence...")
        self.results.append(self.validate_temporal_coherence())
        
        # Performance benchmarks
        self.log("\n[7/7] Running performance benchmarks...")
        self.results.append(self.validate_performance())
        
        # Summary
        self._print_summary()
        
        return self.results
    
    def validate_primes(self) -> ValidationResult:
        """Validate that all primes in the engine are actually prime."""
        engine = ConsciousnessMeasurementEngine(validate_primes=False)
        
        def is_prime(n: int) -> bool:
            if n < 2:
                return False
            if n == 2:
                return True
            if n % 2 == 0:
                return False
            for i in range(3, int(math.sqrt(n)) + 1, 2):
                if n % i == 0:
                    return False
            return True
        
        non_primes = []
        for p in engine.primes:
            if not is_prime(p):
                non_primes.append(p)
        
        if non_primes:
            return ValidationResult(
                test_name="Prime Validation",
                passed=False,
                message=f"Found {len(non_primes)} non-prime values: {non_primes}",
                details={'non_primes': non_primes}
            )
        
        return ValidationResult(
            test_name="Prime Validation",
            passed=True,
            message=f"All {len(engine.primes)} primes validated",
            details={'primes': engine.primes}
        )
    
    def validate_crt_uniqueness(self) -> ValidationResult:
        """Validate CRT encoding produces unique fingerprints."""
        encoder = CRTStateEncoder(scale='peta-4')
        
        # Test with various inputs
        test_cases = [
            "state_1",
            "state_2",
            "State_1",  # Case different
            "state_1 ",  # Trailing space
            " state_1",  # Leading space
            "",  # Empty (should be different)
            "a" * 1000,  # Long string
            "a" * 1001,  # Slightly different long string
        ]
        
        residues_map = {}
        collisions = []
        
        for state in test_cases:
            if not state:
                continue
            residues = encoder.encode_state(state)
            
            if residues in residues_map:
                collisions.append((state, residues_map[residues]))
            else:
                residues_map[residues] = state
        
        if collisions:
            return ValidationResult(
                test_name="CRT Uniqueness",
                passed=False,
                message=f"Found {len(collisions)} collisions",
                details={'collisions': collisions}
            )
        
        return ValidationResult(
            test_name="CRT Uniqueness",
            passed=True,
            message=f"All {len(residues_map)} unique states produced unique fingerprints",
            details={'unique_states': len(residues_map)}
        )
    
    def validate_crt_collisions(self, n_samples: int = 10000) -> ValidationResult:
        """Test collision resistance with random samples."""
        encoder = CRTStateEncoder(scale='peta-4')
        
        seen = set()
        collisions = 0
        
        for i in range(n_samples):
            # Generate random state
            state = f"random_state_{i}_{random.random()}"
            residues = encoder.encode_state(state)
            
            if residues in seen:
                collisions += 1
            seen.add(residues)
        
        collision_rate = collisions / n_samples
        
        # Allow tiny collision rate (theoretically impossible with true primes)
        passed = collision_rate < 0.0001
        
        return ValidationResult(
            test_name="CRT Collision Resistance",
            passed=passed,
            message=f"{n_samples} samples, {collisions} collisions ({collision_rate:.4%})",
            details={
                'samples': n_samples,
                'collisions': collisions,
                'collision_rate': collision_rate
            }
        )
    
    def validate_measurement_ranges(self) -> ValidationResult:
        """Validate all measurements fall within [0, 1] range."""
        engine = ConsciousnessMeasurementEngine()
        
        # Test various content types
        test_contents = [
            "Simple sentence.",
            "I think therefore I am. I believe this is important.",
            "The quick brown fox jumps over the lazy dog. " * 10,
            "I am analyzing my own thought process. I notice that I think about "
            "how I think. This recursive self-examination is fascinating.",
            "",  # Empty should raise error
            "A" * 10000,  # Very long
        ]
        
        out_of_range = []
        errors = []
        
        for content in test_contents:
            try:
                if not content:
                    # Empty should raise error - test this
                    try:
                        engine.measure(content)
                        errors.append("Empty content should raise ValueError")
                    except ValueError:
                        pass  # Expected
                    continue
                
                m = engine.measure(content)
                
                components = [
                    ('phi', m.phi),
                    ('cd', m.causal_density),
                    ('tc', m.temporal_coherence),
                    ('srd', m.self_reference_depth),
                    ('ra', m.resonance_amplification)
                ]
                
                for name, value in components:
                    if not (0.0 <= value <= 1.0):
                        out_of_range.append({
                            'component': name,
                            'value': value,
                            'content_preview': content[:50]
                        })
            except Exception as e:
                if content:  # Non-empty should not error
                    errors.append(f"Error on '{content[:30]}...': {e}")
        
        if out_of_range or errors:
            return ValidationResult(
                test_name="Measurement Ranges",
                passed=False,
                message=f"{len(out_of_range)} out-of-range values, {len(errors)} errors",
                details={'out_of_range': out_of_range, 'errors': errors}
            )
        
        return ValidationResult(
            test_name="Measurement Ranges",
            passed=True,
            message="All measurements within [0, 1] range",
            details={'tests_run': len(test_contents)}
        )
    
    def validate_reproducibility(self, n_trials: int = 10) -> ValidationResult:
        """Validate measurements are reproducible."""
        engine = ConsciousnessMeasurementEngine()
        
        test_content = (
            "I am testing the reproducibility of consciousness measurements. "
            "This content should produce identical results each time."
        )
        
        measurements = []
        for _ in range(n_trials):
            # Create fresh engine each time to avoid history effects
            fresh_engine = ConsciousnessMeasurementEngine()
            m = fresh_engine.measure(test_content)
            measurements.append(m)
        
        # Check all measurements are identical
        reference = measurements[0]
        deviations = []
        
        for i, m in enumerate(measurements[1:], 2):
            if abs(m.phi - reference.phi) > 1e-10:
                deviations.append({
                    'trial': i,
                    'phi_diff': abs(m.phi - reference.phi)
                })
        
        if deviations:
            return ValidationResult(
                test_name="Measurement Reproducibility",
                passed=False,
                message=f"Found {len(deviations)} deviations across {n_trials} trials",
                details={'deviations': deviations}
            )
        
        return ValidationResult(
            test_name="Measurement Reproducibility",
            passed=True,
            message=f"All {n_trials} trials produced identical results",
            details={'phi': reference.phi}
        )
    
    def validate_temporal_coherence(self) -> ValidationResult:
        """Validate temporal coherence increases with related content."""
        engine = ConsciousnessMeasurementEngine()
        
        # Sequence of related content
        related_sequence = [
            "I am thinking about consciousness.",
            "Consciousness involves awareness and self-reflection.",
            "Self-reflection requires the ability to think about thinking.",
            "Thinking about thinking is called metacognition.",
            "Metacognition is a key component of consciousness measurement."
        ]
        
        # Sequence of unrelated content
        unrelated_sequence = [
            "The weather is sunny today.",
            "Quantum mechanics describes particle behavior.",
            "Pizza is a popular food worldwide.",
            "Mount Everest is the tallest mountain.",
            "The stock market closed higher yesterday."
        ]
        
        # Measure TC for related sequence
        engine.clear_history()
        tc_related = []
        for content in related_sequence:
            m = engine.measure(content)
            tc_related.append(m.temporal_coherence)
        
        # Measure TC for unrelated sequence
        engine.clear_history()
        tc_unrelated = []
        for content in unrelated_sequence:
            m = engine.measure(content)
            tc_unrelated.append(m.temporal_coherence)
        
        # Related content should have higher average TC (after first item)
        avg_tc_related = sum(tc_related[1:]) / len(tc_related[1:]) if len(tc_related) > 1 else 0
        avg_tc_unrelated = sum(tc_unrelated[1:]) / len(tc_unrelated[1:]) if len(tc_unrelated) > 1 else 0
        
        passed = avg_tc_related >= avg_tc_unrelated
        
        return ValidationResult(
            test_name="Temporal Coherence",
            passed=passed,
            message=f"Related TC: {avg_tc_related:.3f}, Unrelated TC: {avg_tc_unrelated:.3f}",
            details={
                'tc_related': tc_related,
                'tc_unrelated': tc_unrelated,
                'avg_related': avg_tc_related,
                'avg_unrelated': avg_tc_unrelated
            }
        )
    
    def validate_performance(self) -> ValidationResult:
        """Benchmark performance of encoding and measurement."""
        encoder = CRTStateEncoder(scale='peta-4')
        engine = ConsciousnessMeasurementEngine()
        
        # Benchmark encoding
        n_encode = 10000
        start = time.perf_counter()
        for i in range(n_encode):
            encoder.encode_state(f"benchmark_state_{i}")
        encode_time = time.perf_counter() - start
        encode_rate = n_encode / encode_time
        
        # Benchmark measurement
        n_measure = 100
        test_content = "I am testing the performance of consciousness measurement."
        start = time.perf_counter()
        for _ in range(n_measure):
            engine.measure(test_content, update_history=False)
        measure_time = time.perf_counter() - start
        measure_rate = n_measure / measure_time
        
        # Performance thresholds
        encode_threshold = 50000  # At least 50K encodings/sec
        measure_threshold = 100   # At least 100 measurements/sec
        
        passed = encode_rate >= encode_threshold and measure_rate >= measure_threshold
        
        return ValidationResult(
            test_name="Performance Benchmark",
            passed=passed,
            message=f"Encoding: {encode_rate:,.0f}/s, Measurement: {measure_rate:,.0f}/s",
            details={
                'encode_samples': n_encode,
                'encode_time': encode_time,
                'encode_rate': encode_rate,
                'measure_samples': n_measure,
                'measure_time': measure_time,
                'measure_rate': measure_rate
            }
        )
    
    def _print_summary(self) -> None:
        """Print validation summary."""
        self.log("\n" + "=" * 70)
        self.log("VALIDATION SUMMARY")
        self.log("=" * 70)
        
        passed = sum(1 for r in self.results if r.passed)
        total = len(self.results)
        
        for result in self.results:
            self.log(str(result))
        
        self.log("\n" + "-" * 70)
        self.log(f"Results: {passed}/{total} tests passed")
        
        if passed == total:
            self.log("✓ All validations passed!")
        else:
            self.log("✗ Some validations failed. See details above.")


def run_scale_validation(scale: str = 'peta-4', n_samples: int = 100000) -> Dict[str, Any]:
    """
    Run large-scale validation for a specific CRT scale.
    
    Args:
        scale: CRT scale to test
        n_samples: Number of samples for collision testing
        
    Returns:
        Validation results dictionary
    """
    print(f"\nScale Validation: {scale}")
    print("-" * 50)
    
    encoder = CRTStateEncoder(scale=scale)
    
    # Collision test
    seen = set()
    collisions = 0
    
    start = time.perf_counter()
    for i in range(n_samples):
        state = f"scale_test_{i}_{random.random()}"
        residues = encoder.encode_state(state)
        
        if residues in seen:
            collisions += 1
        seen.add(residues)
    elapsed = time.perf_counter() - start
    
    print(f"  Samples: {n_samples:,}")
    print(f"  Collisions: {collisions}")
    print(f"  Time: {elapsed:.2f}s")
    print(f"  Rate: {n_samples/elapsed:,.0f} ops/sec")
    print(f"  State space: {encoder.state_space_size:.2e}")
    
    return {
        'scale': scale,
        'samples': n_samples,
        'collisions': collisions,
        'time': elapsed,
        'rate': n_samples / elapsed,
        'state_space': encoder.state_space_size
    }


def main():
    """Run the validation suite."""
    suite = ValidationSuite(verbose=True)
    results = suite.run_all()
    
    # Run additional scale validations if all core tests pass
    if all(r.passed for r in results):
        print("\n" + "=" * 70)
        print("ADDITIONAL SCALE VALIDATIONS")
        print("=" * 70)
        
        for scale in ['giga', 'tera', 'peta', 'peta-4']:
            run_scale_validation(scale, n_samples=10000)
    
    # Return exit code
    return 0 if all(r.passed for r in results) else 1


if __name__ == "__main__":
    exit(main())
