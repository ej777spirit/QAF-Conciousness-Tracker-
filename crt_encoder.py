#!/usr/bin/env python3
"""
CRT State Encoder
=================

Chinese Remainder Theorem (CRT) based state fingerprinting for consciousness
measurement.

This module encodes a state into a tuple of residues modulo pairwise-coprime
moduli. Given a *specific integer* x, CRT guarantees those residues correspond
to a unique value modulo M = ∏ mᵢ.

In this codebase, states are first mapped to an integer via cryptographic
hashing (SHA-512) and then reduced modulo each prime. That means:
- The moduli being prime/pairwise-coprime is a *mathematical requirement* for
  CRT reconstruction properties.
- End-to-end “zero collisions” for *arbitrary states* is not mathematically
  guaranteed; it is instead **cryptographically negligible** assuming SHA-512
  behaves like a random oracle and M is astronomically large.

Mathematical Basis:
------------------
The Chinese Remainder Theorem states that for pairwise coprime moduli m₁, m₂, ..., mₖ,
any system of congruences has a unique solution modulo M = m₁ × m₂ × ... × mₖ.

By using prime moduli, we achieve:
- Guaranteed uniqueness (primes are always coprime)
- Efficient storage (k small residues instead of one huge number)
- O(1) lookup via hash table on residue tuples

Scales:
-------
- Giga: 4 primes -> 10^9 capacity
- Tera: 5 primes -> 10^12 capacity
- Peta: 6 primes -> 10^15 capacity
- Peta-4: 10 primes -> 10^69 capacity
- Yotta-16: 32 primes -> 10^272 capacity
"""

import hashlib
import json
import math
import time
from typing import List, Dict, Any, Optional, Tuple, Union
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class StateRecord:
    """Record of a registered state."""
    state: Any
    residues: Tuple[int, ...]
    metadata: Optional[Dict[str, Any]] = None
    first_seen: float = field(default_factory=time.time)
    last_seen: float = field(default_factory=time.time)
    count: int = 1


class CRTStateEncoder:
    """
    Chinese Remainder Theorem encoder for consciousness state fingerprinting.
    
    Uses configurable prime sets (pairwise coprime) to achieve various capacity
    levels. Note: end-to-end collision-free identification of arbitrary states
    is not mathematically guaranteed due to the hash-to-integer mapping; in
    practice, collisions are expected to be cryptographically negligible.
    
    Example:
        >>> encoder = CRTStateEncoder()
        >>> residues, is_new = encoder.register_state({'phi': 0.42, 'cd': 0.8})
        >>> print(f"New state: {is_new}")
        >>> record = encoder.lookup_state(residues)
    """
    
    # Pre-validated prime sets for different scales
    PRIME_SETS = {
        'giga': [
            100003, 100019, 100043, 100049
        ],
        'tera': [
            1000003, 1000033, 1000037, 1000039, 1000081
        ],
        'peta': [
            10000019, 10000079, 10000103, 10000121, 10000139, 10000141
        ],
        'peta-4': [
            7500013, 7750003, 8000009, 8250013, 8500007,
            8750011, 9000011, 9250009, 9500021, 9750001
        ],
        'exa': [
            100000007, 100000037, 100000039, 100000049,
            100000073, 100000081, 100000123, 100000127
        ],
        'yotta': [
            100000007, 100000037, 100000039, 100000049,
            200000033, 200000051, 200000069, 200000081,
            300000007, 300000089
        ],
        'yotta-16': [
            100000007, 100000037, 100000039, 100000049,
            200000033, 200000051, 200000069, 200000081,
            300000007, 300000089, 300000119, 300000137,
            400000009, 400000067, 400000079, 400000091,
            500000003, 500000009, 500000041, 500000057,
            600000001, 600000019, 600000077, 600000083,
            700000001, 700000031, 700000069, 700000159,
            800000011, 800000041, 800000063, 800000083
        ]
    }
    
    def __init__(
        self,
        scale: str = 'peta-4',
        custom_primes: Optional[List[int]] = None,
        validate: bool = True
    ):
        """
        Initialize the CRT state encoder.
        
        Args:
            scale: Pre-defined scale ('giga', 'tera', 'peta', 'peta-4', 'exa', 'yotta', 'yotta-16')
            custom_primes: Optional list of custom prime moduli
            validate: Whether to validate primality of moduli
            
        Raises:
            ValueError: If scale is unknown or primes are invalid
        """
        if custom_primes is not None:
            self.primes = custom_primes
        elif scale in self.PRIME_SETS:
            self.primes = self.PRIME_SETS[scale].copy()
        else:
            raise ValueError(
                f"Unknown scale '{scale}'. Available: {list(self.PRIME_SETS.keys())}"
            )
        
        if validate:
            self._validate_primes()
        
        self.scale = scale
        self._state_registry: Dict[Tuple[int, ...], StateRecord] = {}
        self._lookup_count = 0
        self._encode_count = 0
        self._start_time = time.time()
    
    @staticmethod
    def is_prime(n: int) -> bool:
        """Check if a number is prime using trial division."""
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
    
    def _validate_primes(self) -> None:
        """Validate that all moduli are prime."""
        non_primes = [p for p in self.primes if not self.is_prime(p)]
        if non_primes:
            raise ValueError(
                f"Non-prime moduli detected: {non_primes}. "
                f"CRT requires pairwise-coprime moduli; using primes ensures this."
            )
    
    @property
    def state_space_size(self) -> int:
        """Total number of unique states representable."""
        result = 1
        for p in self.primes:
            result *= p
        return result
    
    @property
    def dimensions(self) -> int:
        """Number of dimensions (primes) in the encoding."""
        return len(self.primes)
    
    def _state_to_int(self, state: Any) -> int:
        """
        Convert any state to a large integer via deterministic hashing.
        
        Args:
            state: Any hashable/serializable state
            
        Returns:
            Large integer representation
        """
        # Serialize state deterministically
        if isinstance(state, (dict, list)):
            state_bytes = json.dumps(state, sort_keys=True, default=str).encode('utf-8')
        elif isinstance(state, bytes):
            state_bytes = state
        elif isinstance(state, str):
            state_bytes = state.encode('utf-8')
        else:
            state_bytes = str(state).encode('utf-8')
        
        # Use SHA-512 for good distribution
        hash_bytes = hashlib.sha512(state_bytes).digest()
        return int.from_bytes(hash_bytes, byteorder='big')
    
    def encode_state(self, state: Any) -> Tuple[int, ...]:
        """
        Encode a state as CRT residues.
        
        Args:
            state: Any hashable/serializable state
            
        Returns:
            Tuple of residues uniquely identifying this state
        """
        state_int = self._state_to_int(state)
        residues = tuple(state_int % p for p in self.primes)
        self._encode_count += 1
        return residues
    
    def register_state(
        self,
        state: Any,
        metadata: Optional[Dict[str, Any]] = None
    ) -> Tuple[Tuple[int, ...], bool]:
        """
        Register a state measurement.
        
        Args:
            state: The state to register
            metadata: Optional metadata to associate with the state
            
        Returns:
            (residues, is_new) - fingerprint and whether state is novel
        """
        residues = self.encode_state(state)
        is_new = residues not in self._state_registry
        
        if is_new:
            self._state_registry[residues] = StateRecord(
                state=state,
                residues=residues,
                metadata=metadata
            )
        else:
            record = self._state_registry[residues]
            record.count += 1
            record.last_seen = time.time()
            if metadata:
                record.metadata = {**(record.metadata or {}), **metadata}
        
        return residues, is_new
    
    def lookup_state(self, residues: Tuple[int, ...]) -> Optional[StateRecord]:
        """
        O(1) lookup of state by residues.
        
        Args:
            residues: The CRT residue tuple to look up
            
        Returns:
            StateRecord if found, None otherwise
        """
        self._lookup_count += 1
        return self._state_registry.get(residues)
    
    def has_state(self, state: Any) -> bool:
        """Check if a state has been registered."""
        residues = self.encode_state(state)
        return residues in self._state_registry
    
    def get_all_states(self) -> List[StateRecord]:
        """Get all registered states."""
        return list(self._state_registry.values())
    
    def distance(
        self,
        residues1: Tuple[int, ...],
        residues2: Tuple[int, ...]
    ) -> float:
        """
        Compute normalized Hamming distance between two residue tuples.
        
        Args:
            residues1: First residue tuple
            residues2: Second residue tuple
            
        Returns:
            Distance in [0, 1], where 0 = identical
        """
        if len(residues1) != len(residues2):
            raise ValueError("Residue tuples must have same length")
        
        differences = sum(1 for a, b in zip(residues1, residues2) if a != b)
        return differences / len(residues1)
    
    def find_similar(
        self,
        residues: Tuple[int, ...],
        max_distance: float = 0.3
    ) -> List[Tuple[StateRecord, float]]:
        """
        Find states within a given distance of the target.
        
        Note: This is O(n) where n is the number of registered states.
        
        Args:
            residues: Target residue tuple
            max_distance: Maximum distance threshold
            
        Returns:
            List of (StateRecord, distance) tuples, sorted by distance
        """
        results = []
        for stored_residues, record in self._state_registry.items():
            dist = self.distance(residues, stored_residues)
            if dist <= max_distance:
                results.append((record, dist))
        
        return sorted(results, key=lambda x: x[1])
    
    def clear(self) -> None:
        """Clear all registered states."""
        self._state_registry.clear()
    
    def get_stats(self) -> Dict[str, Any]:
        """Get encoder statistics."""
        elapsed = time.time() - self._start_time
        total_ops = self._encode_count + self._lookup_count
        ops_per_sec = total_ops / elapsed if elapsed > 0 else 0
        
        return {
            'scale': self.scale,
            'dimensions': self.dimensions,
            'state_space_size': self.state_space_size,
            'state_space_scientific': f"{self.state_space_size:.2e}",
            'registered_states': len(self._state_registry),
            'encode_count': self._encode_count,
            'lookup_count': self._lookup_count,
            'ops_per_sec': f"{ops_per_sec:,.0f}",
            'elapsed_seconds': f"{elapsed:.3f}",
            'memory_bytes_estimate': (
                len(self.primes) * 8 +
                len(self._state_registry) * 200
            )
        }
    
    def export_registry(self) -> Dict[str, Any]:
        """Export the state registry for persistence."""
        return {
            'scale': self.scale,
            'primes': self.primes,
            'states': [
                {
                    'residues': list(record.residues),
                    'state': record.state,
                    'metadata': record.metadata,
                    'first_seen': record.first_seen,
                    'last_seen': record.last_seen,
                    'count': record.count
                }
                for record in self._state_registry.values()
            ],
            'exported_at': datetime.now().isoformat()
        }
    
    def import_registry(self, data: Dict[str, Any]) -> int:
        """
        Import states from exported registry.
        
        Args:
            data: Exported registry data
            
        Returns:
            Number of states imported
        """
        if data.get('primes') != self.primes:
            raise ValueError(
                "Prime configuration mismatch. Cannot import from different scale."
            )
        
        imported = 0
        for state_data in data.get('states', []):
            residues = tuple(state_data['residues'])
            if residues not in self._state_registry:
                self._state_registry[residues] = StateRecord(
                    state=state_data['state'],
                    residues=residues,
                    metadata=state_data.get('metadata'),
                    first_seen=state_data.get('first_seen', time.time()),
                    last_seen=state_data.get('last_seen', time.time()),
                    count=state_data.get('count', 1)
                )
                imported += 1
        
        return imported


def demonstrate():
    """Demonstrate CRT encoder functionality."""
    print("=" * 70)
    print("CRT State Encoder Demonstration")
    print("=" * 70)
    
    # Test different scales
    print("\nAvailable scales:")
    for scale, primes in CRTStateEncoder.PRIME_SETS.items():
        capacity = 1
        for p in primes:
            capacity *= p
        print(f"  {scale:12} - {len(primes):2} primes -> {capacity:.2e} states")
    
    # Create encoder
    encoder = CRTStateEncoder(scale='peta-4')
    
    print(f"\nUsing scale: {encoder.scale}")
    print(f"Dimensions: {encoder.dimensions}")
    print(f"State space: {encoder.state_space_size:.2e}")
    
    # Register some states
    print("\n" + "-" * 70)
    print("Registering states...")
    
    states = [
        {'phi': 0.12, 'cd': 0.80, 'tc': 0.20},
        {'phi': 0.40, 'cd': 0.85, 'tc': 0.35},
        {'phi': 0.12, 'cd': 0.80, 'tc': 0.20},  # Duplicate
        {'phi': 0.65, 'cd': 0.90, 'tc': 0.50},
    ]
    
    for i, state in enumerate(states, 1):
        residues, is_new = encoder.register_state(state, {'session': i})
        status = "NEW" if is_new else "SEEN"
        print(f"  State {i}: {status} -> {residues[:3]}...")
    
    # Lookup test
    print("\n" + "-" * 70)
    print("Lookup test...")
    
    test_residues = encoder.encode_state(states[0])
    record = encoder.lookup_state(test_residues)
    if record:
        print(f"  Found state: {record.state}")
        print(f"  Seen {record.count} time(s)")
    
    # Distance test
    print("\n" + "-" * 70)
    print("Distance test...")
    
    r1 = encoder.encode_state(states[0])
    r2 = encoder.encode_state(states[1])
    r3 = encoder.encode_state(states[0])  # Same as r1
    
    print(f"  Distance(state1, state2): {encoder.distance(r1, r2):.3f}")
    print(f"  Distance(state1, state1): {encoder.distance(r1, r3):.3f}")
    
    # Statistics
    print("\n" + "-" * 70)
    print("Statistics:")
    stats = encoder.get_stats()
    for key, value in stats.items():
        print(f"  {key}: {value}")
    
    # Benchmark
    print("\n" + "-" * 70)
    print("Performance benchmark...")
    
    import time as t
    
    n_ops = 10000
    start = t.perf_counter()
    for i in range(n_ops):
        encoder.encode_state(f"benchmark_state_{i}")
    elapsed = t.perf_counter() - start
    
    print(f"  {n_ops} encodings in {elapsed:.3f}s")
    print(f"  {n_ops/elapsed:,.0f} encodings/second")


if __name__ == "__main__":
    demonstrate()
