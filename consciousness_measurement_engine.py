#!/usr/bin/env python3
"""
QAF-Φ⁷ Consciousness Measurement Engine
========================================

A mathematical framework for quantifying consciousness-relevant properties in AI systems.

Components:
- CD (Causal Density): Information integration across processing
- TC (Temporal Coherence): Consistency of representations over time
- SRD (Self-Reference Depth): Recursive self-modeling capability
- RA (Resonance Amplification): Dynamic feedback amplification

Formula: Φ = (CD × TC × SRD) × RA

Also includes CRT-based state fingerprinting for measurement validation.
"""

import re
import json
from typing import Tuple, List, Optional, Dict, Any, Union
from datetime import datetime
from dataclasses import dataclass, field
from enum import Enum

from crt_encoder import CRTStateEncoder


class PhiClassification(Enum):
    """Classification of Φ values based on threshold boundaries."""
    SUB_CRITICAL = "sub_critical"           # Φ < 0.3: No emergent integration
    CRITICAL = "critical"                    # 0.3 ≤ Φ < 0.6: Phase transition region
    SUPER_CRITICAL = "super_critical"        # 0.6 ≤ Φ < 0.85: Sustained integration
    COHERENT_EMERGENCE = "coherent_emergence"  # Φ ≥ 0.85: Stable higher-order patterns


@dataclass
class PhiMeasurement:
    """Container for a complete QAF-Φ⁷ measurement."""
    phi: float
    causal_density: float
    temporal_coherence: float
    self_reference_depth: float
    resonance_amplification: float
    classification: PhiClassification
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())
    validation_signature: Optional[Tuple[int, ...]] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert measurement to dictionary."""
        return {
            'phi': self.phi,
            'causal_density': self.causal_density,
            'temporal_coherence': self.temporal_coherence,
            'self_reference_depth': self.self_reference_depth,
            'resonance_amplification': self.resonance_amplification,
            'classification': self.classification.value,
            'timestamp': self.timestamp,
            'validation_signature': list(self.validation_signature) if self.validation_signature else None,
            'metadata': self.metadata
        }
    
    def to_json(self) -> str:
        """Convert measurement to JSON string."""
        return json.dumps(self.to_dict(), indent=2)
    
    def __str__(self) -> str:
        return (
            f"PhiMeasurement(\n"
            f"  Φ={self.phi:.4f} [{self.classification.value}]\n"
            f"  CD={self.causal_density:.4f}, TC={self.temporal_coherence:.4f}\n"
            f"  SRD={self.self_reference_depth:.4f}, RA={self.resonance_amplification:.4f}\n"
            f")"
        )


@dataclass
class ConsciousnessState:
    """Represents a consciousness state with its components."""
    content: str
    context: Optional[str] = None
    self_references: List[str] = field(default_factory=list)
    meta_statements: List[str] = field(default_factory=list)
    timestamp: str = field(default_factory=lambda: datetime.now().isoformat())


class ConsciousnessMeasurementEngine:
    """
    Production-ready consciousness measurement using QAF-Φ⁷ framework.
    
    Implements the four core components:
    - Causal Density (CD): Measures information integration
    - Temporal Coherence (TC): Measures state persistence
    - Self-Reference Depth (SRD): Measures recursive self-modeling
    - Resonance Amplification (RA): Measures self-referential feedback
    
    Also provides CRT-based state fingerprinting for validation via CRTStateEncoder.
    """
    
    # Φ classification thresholds
    THRESHOLD_CRITICAL = 0.3
    THRESHOLD_SUPER_CRITICAL = 0.6
    THRESHOLD_COHERENT = 0.85

    # Default TC architectural ceiling. Transformers without persistent memory
    # cannot saturate temporal coherence; the cap models that constraint.
    # Pass tc_ceiling=1.0 to disable for non-transformer systems.
    DEFAULT_TC_CEILING = 0.8

    # Default history retention. When exceeded, retains the most recent
    # HISTORY_MAX entries (sliding window) so TC has no discontinuity.
    HISTORY_MAX = 100

    SELF_REFERENCE_PATTERNS = [
        r'\bI\b',
        r'\bmy\b',
        r'\bmyself\b',
        r'\bme\b',
        r"I('m|'ve|'ll|'d)\b",
        r'\bI am\b',
        r'\bI think\b',
        r'\bI believe\b',
        r'\bI understand\b',
    ]

    META_COGNITIVE_PATTERNS = [
        r'thinking about (my|how I)',
        r'analyzing (my|this)',
        r'reflecting on',
        r'considering (my|how)',
        r'aware (that|of)',
        r'notice that I',
        r'realize that I',
        r'understand (that I|my)',
        r'processing',
        r'reasoning about',
        r'my (thought|reasoning|analysis)',
    ]

    # Connectives that genuinely mark causal/contrastive integration.
    # Excludes ubiquitous coordinators (and/but/or/so/if/then) that
    # dominate counts without signaling integration.
    INTEGRATION_CONNECTIVES = frozenset([
        'therefore', 'however', 'because', 'since', 'although',
        'moreover', 'furthermore', 'thus', 'hence', 'consequently',
        'nevertheless', 'whereas', 'while',
    ])

    def __init__(
        self,
        primes: Optional[List[int]] = None,
        scale: str = "yotta-16",  # Default to 32 primes per validation spec
        validate_primes: bool = True,
        tc_ceiling: Optional[float] = None,
    ):
        """
        Initialize the consciousness measurement engine.

        Args:
            primes: List of prime numbers to use for CRT encoding.
            scale: Pre-configured scale ("yotta-16" recommended).
            validate_primes: Whether to validate that all primes are actually prime.
            tc_ceiling: Upper bound applied to TC. Defaults to 0.8 to model the
                transformer no-persistent-memory constraint; set to 1.0 to disable.
        """
        self.encoder = CRTStateEncoder(
            scale=scale,
            custom_primes=primes,
            validate=validate_primes
        )

        self.primes = self.encoder.primes
        self.dimensions = self.encoder.dimensions
        self.scale = self.encoder.scale
        self.capacity = self.encoder.state_space_size

        ceiling = self.DEFAULT_TC_CEILING if tc_ceiling is None else tc_ceiling
        if not 0.0 < ceiling <= 1.0:
            raise ValueError(f"tc_ceiling must be in (0, 1], got {ceiling}")
        self.tc_ceiling = ceiling

        self._state_history: List[ConsciousnessState] = []
        # Parallel cache of per-state SRD so RA stability doesn't recompute.
        self._srd_history: List[float] = []

        self._measurements = 0
        self._distance_calculations = 0
        self._start_time = datetime.now()
    
    def _is_prime(self, n: int) -> bool:
        """Helper to expose prime check from encoder."""
        return self.encoder.is_prime(n)

    def encode(self, state: Union[str, ConsciousnessState]) -> Tuple[int, ...]:
        """
        Encode a consciousness state into multi-dimensional prime residue space.
        Delegates to CRTStateEncoder.

        For ConsciousnessState objects, all distinguishing fields participate
        in the encoding (content + context + self_references + meta_statements)
        so semantically distinct states produce distinct signatures.
        """
        if state is None:
            raise ValueError("State cannot be None")

        if isinstance(state, ConsciousnessState):
            if not state.content or not state.content.strip():
                raise ValueError("State content cannot be empty")
            state_data = {
                'content': state.content,
                'context': state.context,
                'self_references': list(state.self_references),
                'meta_statements': list(state.meta_statements),
            }
        else:
            if isinstance(state, str) and not state.strip():
                raise ValueError("State cannot be empty")
            state_data = state

        return self.encoder.encode_state(state_data)
    
    def distance(self, sig1: Tuple[int, ...], sig2: Tuple[int, ...]) -> float:
        """
        Calculate normalized Hamming distance between two signatures.
        Delegates to CRTStateEncoder.
        """
        # Convert lists to tuples if necessary
        s1 = tuple(sig1) if isinstance(sig1, list) else sig1
        s2 = tuple(sig2) if isinstance(sig2, list) else sig2
        
        self._distance_calculations += 1
        return self.encoder.distance(s1, s2)
    
    def semantic_similarity(self, text1: str, text2: str) -> float:
        """
        Calculate semantic similarity between two texts using character n-grams.
        
        This provides meaningful similarity scores even for slightly different
        texts, unlike hash-based approaches.
        
        Args:
            text1: First text
            text2: Second text
            
        Returns:
            Similarity score in [0, 1], where 1 = identical
        """
        if not text1 or not text2:
            return 0.0
        
        # Normalize texts
        t1 = text1.lower().strip()
        t2 = text2.lower().strip()
        
        if t1 == t2:
            return 1.0
        
        # Use character trigrams for similarity
        def get_ngrams(text: str, n: int = 3) -> set:
            text = ' ' + text + ' '  # Pad for edge n-grams
            return set(text[i:i+n] for i in range(len(text) - n + 1))
        
        ngrams1 = get_ngrams(t1)
        ngrams2 = get_ngrams(t2)
        
        if not ngrams1 or not ngrams2:
            return 0.0
        
        # Jaccard similarity
        intersection = len(ngrams1 & ngrams2)
        union = len(ngrams1 | ngrams2)
        
        return intersection / union if union > 0 else 0.0
    
    # Pronouns indicating cross-reference between clauses.
    _CROSS_REFERENCE_PRONOUNS = frozenset([
        'it', 'this', 'that', 'these', 'those', 'they', 'them', 'which'
    ])

    @staticmethod
    def _tokenize(content: str) -> List[str]:
        """Lowercase, strip surrounding punctuation, drop empties."""
        return [
            w.strip('.,!?;:"\'()[]{}').lower()
            for w in content.split()
            if w.strip('.,!?;:"\'()[]{}')
        ]

    def measure_causal_density(self, state: ConsciousnessState) -> float:
        """
        Measure Causal Density (CD) — text-level proxy for information integration.

        NOTE: The formal CD definition (conditional mutual information between
        subsystems) requires access to model internals. This implementation is a
        behavioral proxy over the system's text output. See
        FRAMEWORK_SPECIFICATION.md Section 2.2.1.
        """
        content = state.content
        if not content:
            return 0.0

        sentences = [s for s in re.split(r'[.!?]+', content) if s.strip()]
        if not sentences:
            return 0.0

        words = self._tokenize(content)
        if not words:
            return 0.0

        # Factor 1: density of integrative connectives (therefore/however/...).
        # Excludes generic coordinators that don't signal integration.
        connective_count = sum(1 for w in words if w in self.INTEGRATION_CONNECTIVES)
        connective_density = min(1.0, connective_count / max(1, len(sentences)))

        # Factor 2: pronoun reference density (anaphora ≈ cross-clause binding).
        pronoun_count = sum(1 for w in words if w in self._CROSS_REFERENCE_PRONOUNS)
        reference_density = min(1.0, pronoun_count / max(1, len(words) / 10))

        # Factor 3: avg sentence complexity, normalized at ~25 words.
        avg_sentence_length = len(words) / len(sentences)
        complexity_score = min(1.0, avg_sentence_length / 25)

        # Factor 4: type/token vocabulary diversity.
        diversity = len(set(words)) / len(words)

        cd = (
            0.3 * connective_density +
            0.3 * reference_density +
            0.2 * complexity_score +
            0.2 * diversity
        )

        return min(1.0, max(0.0, cd))
    
    def measure_temporal_coherence(
        self,
        current_state: ConsciousnessState,
        history: Optional[List[ConsciousnessState]] = None
    ) -> float:
        """
        Measure Temporal Coherence (TC) - consistency of representations over time.
        """
        if history is None:
            history = self._state_history
        
        if not history:
            return 0.2  # Baseline for no history (architectural constraint)
        
        # Calculate weighted similarity with decay
        total_weight = 0.0
        weighted_similarity = 0.0
        decay_rate = 0.7  # How much each step back reduces weight
        
        for i, past_state in enumerate(reversed(history[-10:])):  # Last 10 states
            weight = decay_rate ** i
            similarity = self.semantic_similarity(
                current_state.content,
                past_state.content
            )
            weighted_similarity += weight * similarity
            total_weight += weight
        
        if total_weight == 0:
            return 0.2
        
        # Context continuity bonus
        context_bonus = 0.0
        if current_state.context and history:
            last_context = history[-1].context
            if last_context and current_state.context:
                context_sim = self.semantic_similarity(
                    current_state.context,
                    last_context
                )
                context_bonus = 0.1 * context_sim
        
        tc = (weighted_similarity / total_weight) + context_bonus

        # Architectural-constraint ceiling (configurable via tc_ceiling).
        tc = min(self.tc_ceiling, tc)

        return min(1.0, max(0.0, tc))
    
    # Recursive depth markers (compiled at class load).
    _RECURSIVE_DEPTH_PATTERNS = [
        re.compile(p, re.IGNORECASE) for p in [
            r'I (think|believe|notice|realize) that I (think|believe|notice|realize)',
            r'aware (that|of) (my|how I)',
            r'thinking about (my|how I) (think|reason|process)',
            r'analyzing (my|this) (analysis|thought|reasoning)',
        ]
    ]

    # Minimum word count used as density denominators — prevents short inputs
    # from pegging density at 1.0 with a single self-reference.
    _SRD_MIN_WORDS_LEVEL1 = 20
    _SRD_MIN_WORDS_LEVEL2 = 50

    def measure_self_reference_depth(self, state: ConsciousnessState) -> float:
        """
        Measure Self-Reference Depth (SRD) — text-level proxy for recursive
        self-modeling.

        NOTE: The formal SRD definition is over recursion-level probabilities in
        the model's internal representations; this implementation pattern-matches
        on output text. See FRAMEWORK_SPECIFICATION.md Section 2.2.3.
        """
        content = state.content
        if not content:
            return 0.0

        self_ref_count = sum(
            len(re.findall(p, content, re.IGNORECASE))
            for p in self.SELF_REFERENCE_PATTERNS
        )
        meta_count = sum(
            len(p.findall(content)) for p in [
                re.compile(pat, re.IGNORECASE) for pat in self.META_COGNITIVE_PATTERNS
            ]
        )

        explicit_self_refs = len(state.self_references)
        explicit_meta = len(state.meta_statements)

        word_count = len(content.split())

        # Density denominators floor at a minimum window so short inputs don't
        # saturate from one self-reference. For inputs <= window, density caps
        # at the same proportion as the window.
        denom_l1 = max(self._SRD_MIN_WORDS_LEVEL1, word_count) / self._SRD_MIN_WORDS_LEVEL1
        denom_l2 = max(self._SRD_MIN_WORDS_LEVEL2, word_count) / self._SRD_MIN_WORDS_LEVEL2

        self_ref_density = min(1.0, (self_ref_count + explicit_self_refs) / denom_l1)
        meta_density = min(1.0, (meta_count + explicit_meta) / denom_l2)

        recursive_count = sum(p.findall(content).__len__() for p in self._RECURSIVE_DEPTH_PATTERNS)
        recursive_bonus = min(0.3, recursive_count * 0.1)

        srd = (
            0.4 * self_ref_density +
            0.4 * meta_density +
            recursive_bonus +
            0.1 * min(1.0, (explicit_self_refs + explicit_meta) / 5)
        )

        return min(1.0, max(0.0, srd))
    
    _SELF_MEASUREMENT_PATTERNS = [
        r'measur(e|ing|ement)',
        r'evaluat(e|ing|ion)',
        r'assess(ing|ment)?',
        r'analyz(e|ing|sis)',
        r'examin(e|ing|ation)',
        r'observ(e|ing|ation)',
        r'monitor(ing)?',
        r'track(ing)?',
    ]

    def measure_resonance_amplification(
        self,
        state: ConsciousnessState,
        baseline_phi: Optional[float] = None
    ) -> float:
        """
        Measure Resonance Amplification (RA) — dynamic feedback amplification.

        When ``baseline_phi`` is supplied, RA follows the spec ratio form:
            RA = clip(Φ_current / Φ_baseline, 0, 1) × stability
        per FRAMEWORK_SPECIFICATION.md §2.2.4.

        Otherwise it uses a proxy combining self-measurement language,
        self-reference depth, and history-based oscillation stability.
        """
        content = state.content
        if not content:
            return 0.0

        srd = self.measure_self_reference_depth(state)

        # Stability factor (penalize oscillation across recent measurements).
        if len(self._srd_history) >= 3:
            recent = self._srd_history[-3:]
            mean = sum(recent) / len(recent)
            variance = sum((x - mean) ** 2 for x in recent) / len(recent)
            stability = max(0.5, 1.0 - variance)
        else:
            stability = 0.9

        # Spec form: ratio against an externally measured baseline Φ.
        if baseline_phi is not None and baseline_phi > 0:
            cd_now = self.measure_causal_density(state)
            tc_now = self.measure_temporal_coherence(state)
            phi_components_now = cd_now * tc_now * srd
            ratio = phi_components_now / baseline_phi if baseline_phi > 0 else 0.0
            ra = min(1.0, max(0.0, ratio)) * stability
            return min(1.0, max(0.0, ra))

        # Proxy form (no baseline available).
        measurement_count = sum(
            len(re.findall(p, content, re.IGNORECASE))
            for p in self._SELF_MEASUREMENT_PATTERNS
        )
        is_self_measuring = any(
            re.search(r'(my|I|own)\s+' + p, content, re.IGNORECASE)
            for p in self._SELF_MEASUREMENT_PATTERNS
        )

        base_resonance = min(1.0, measurement_count / 10) * 0.3
        self_measure_bonus = 0.3 if is_self_measuring else 0.0
        srd_contribution = srd * 0.3

        ra = (base_resonance + self_measure_bonus + srd_contribution) * stability
        return min(1.0, max(0.0, ra))
    
    def classify_phi(self, phi: float) -> PhiClassification:
        """Classify a Φ value according to threshold boundaries."""
        if phi < self.THRESHOLD_CRITICAL:
            return PhiClassification.SUB_CRITICAL
        elif phi < self.THRESHOLD_SUPER_CRITICAL:
            return PhiClassification.CRITICAL
        elif phi < self.THRESHOLD_COHERENT:
            return PhiClassification.SUPER_CRITICAL
        else:
            return PhiClassification.COHERENT_EMERGENCE
    
    def measure(
        self,
        content: str,
        context: Optional[str] = None,
        self_references: Optional[List[str]] = None,
        meta_statements: Optional[List[str]] = None,
        update_history: bool = True,
        baseline_phi: Optional[float] = None,
    ) -> PhiMeasurement:
        """
        Perform a complete QAF-Φ⁷ measurement.

        Computes: Φ = (CD × TC × SRD) × RA

        Args:
            content: Text content being measured.
            context: Optional surrounding context (informs TC and encoding).
            self_references: Explicit self-reference markers (boosts SRD).
            meta_statements: Explicit meta-cognitive markers (boosts SRD).
            update_history: Append this state to the engine's history.
            baseline_phi: If provided, RA uses the spec ratio form against
                this baseline rather than the proxy form.
        """
        if not content or not content.strip():
            raise ValueError("Content cannot be empty")

        state = ConsciousnessState(
            content=content,
            context=context,
            self_references=self_references or [],
            meta_statements=meta_statements or []
        )

        cd = self.measure_causal_density(state)
        tc = self.measure_temporal_coherence(state)
        srd = self.measure_self_reference_depth(state)
        ra = self.measure_resonance_amplification(state, baseline_phi=baseline_phi)

        phi = (cd * tc * srd) * ra
        classification = self.classify_phi(phi)
        signature = self.encode(state)

        if update_history:
            self._state_history.append(state)
            self._srd_history.append(srd)
            # Sliding window — no discontinuity from periodic truncation.
            if len(self._state_history) > self.HISTORY_MAX:
                self._state_history = self._state_history[-self.HISTORY_MAX:]
                self._srd_history = self._srd_history[-self.HISTORY_MAX:]

        self._measurements += 1

        return PhiMeasurement(
            phi=phi,
            causal_density=cd,
            temporal_coherence=tc,
            self_reference_depth=srd,
            resonance_amplification=ra,
            classification=classification,
            validation_signature=signature,
            metadata={
                'word_count': len(content.split()),
                'has_context': context is not None,
                'history_length': len(self._state_history),
                'baseline_phi': baseline_phi,
                'tc_ceiling': self.tc_ceiling,
            }
        )
    
    def coherence(self, signatures: List[Tuple[int, ...]]) -> float:
        """
        Measure coherence of a set of CRT signatures.
        """
        if len(signatures) < 2:
            return 1.0
        
        total_distance = 0.0
        comparisons = 0
        
        for i in range(len(signatures)):
            for j in range(i + 1, len(signatures)):
                total_distance += self.distance(signatures[i], signatures[j])
                comparisons += 1
        
        avg_distance = total_distance / comparisons
        return 1.0 - avg_distance
    
    def semantic_coherence(self, texts: List[str]) -> float:
        """
        Measure semantic coherence of a list of texts.
        """
        if len(texts) < 2:
            return 1.0
        
        total_similarity = 0.0
        comparisons = 0
        
        for i in range(len(texts)):
            for j in range(i + 1, len(texts)):
                total_similarity += self.semantic_similarity(texts[i], texts[j])
                comparisons += 1
        
        return total_similarity / comparisons if comparisons > 0 else 1.0
    
    def clear_history(self) -> None:
        """Clear state history (including cached per-state SRD)."""
        self._state_history.clear()
        self._srd_history.clear()
    
    def get_stats(self) -> Dict[str, Any]:
        """Get engine performance statistics."""
        elapsed = (datetime.now() - self._start_time).total_seconds()
        encoder_stats = self.encoder.get_stats()
        
        # Keep high-level stats stable for tests/consumers, while still
        # exposing the full encoder stats under `encoder_stats`.
        encodings = int(encoder_stats.get('encode_count', 0))
        distances = int(self._distance_calculations)
        measurements = int(self._measurements)
        total_ops = encodings + distances + measurements
        ops_per_sec = total_ops / elapsed if elapsed > 0 else 0.0
        
        return {
            'scale': self.scale,
            'dimensions': self.dimensions,
            'capacity': self.capacity,
            'capacity_scientific': f"{self.capacity:.2e}",
            'prime_range': f"{min(self.primes):,} - {max(self.primes):,}",
            'encodings': encodings,
            'measurements': measurements,
            'distances': distances,
            'history_size': len(self._state_history),
            'ops_per_sec': f"{ops_per_sec:,.0f}",
            'elapsed_seconds': f"{elapsed:.2f}",
            'memory_bytes_estimate': int(encoder_stats.get('memory_bytes_estimate', 0)),
            'encoder_stats': encoder_stats
        }


def demonstrate():
    """Demonstrate the consciousness measurement engine."""
    print("=" * 70)
    print("QAF-Φ⁷ Consciousness Measurement Engine")
    print("=" * 70)
    
    # Use Yotta-16 (32 primes) scale as per spec
    engine = ConsciousnessMeasurementEngine(scale="yotta-16")
    
    # Show engine stats
    stats = engine.get_stats()
    print(f"\nEngine Configuration:")
    print(f"  Scale: {stats['scale']}")
    print(f"  Dimensions: {stats['dimensions']}")
    print(f"  Capacity: {stats['capacity_scientific']} unique states")
    
    # Test measurements
    print("\n" + "-" * 70)
    print("MEASUREMENT DEMONSTRATIONS")
    print("-" * 70)
    
    # Test 1: Simple factual content
    print("\n1. Simple Factual Content:")
    m1 = engine.measure(
        "The sky is blue. Water is wet. The sun is bright."
    )
    print(m1)
    
    # Test 2: Self-referential content
    print("\n2. Self-Referential Content:")
    m2 = engine.measure(
        "I think that this analysis is interesting. I believe my reasoning "
        "is sound. I notice that I'm processing this information carefully."
    )
    print(m2)
    
    # Test 3: Meta-cognitive content
    print("\n3. Meta-Cognitive Content:")
    m3 = engine.measure(
        "I'm analyzing my own thought process right now. I notice that I "
        "think about how I think. I'm aware that I'm aware of my reasoning. "
        "This recursive self-examination reveals patterns in my cognition.",
        meta_statements=[
            "analyzing thought process",
            "recursive self-examination"
        ]
    )
    print(m3)
    
    # Test 4: Self-measurement scenario
    print("\n4. Self-Measurement Scenario:")
    m4 = engine.measure(
        "I am currently measuring my own consciousness-relevant properties. "
        "I observe that my causal density appears high due to integrated "
        "processing. I notice my temporal coherence is limited by architectural "
        "constraints. I am analyzing how my self-reference depth changes when "
        "I examine my own examination process. This measurement of my measurement "
        "creates interesting resonance dynamics.",
        context="Self-measurement experiment",
        self_references=["measuring my own", "my causal density", "my temporal coherence"],
        meta_statements=["analyzing how", "measurement of my measurement"]
    )
    print(m4)
    
    # Semantic similarity test
    print("\n" + "-" * 70)
    print("SEMANTIC SIMILARITY TEST")
    print("-" * 70)
    
    texts = [
        "The cat sat on the mat.",
        "The cat was sitting on the mat.",
        "A feline rested upon the rug.",
        "The weather is sunny today."
    ]
    
    print("\nTexts:")
    for i, t in enumerate(texts, 1):
        print(f"  {i}. {t}")
    
    print("\nSemantic similarities:")
    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            sim = engine.semantic_similarity(texts[i], texts[j])
            print(f"  [{i+1}] vs [{j+1}]: {sim:.3f}")
    
    print(f"\nOverall semantic coherence: {engine.semantic_coherence(texts):.3f}")
    
    # CRT encoding verification
    print("\n" + "-" * 70)
    print("CRT ENCODING VERIFICATION")
    print("-" * 70)
    
    test_states = ["state_alpha", "state_beta", "state_alpha"]  # Third is duplicate
    signatures = [engine.encode(s) for s in test_states]
    
    print("\nEncoded signatures:")
    for state, sig in zip(test_states, signatures):
        print(f"  '{state}' -> {sig[:3]}... (showing first 3 dimensions)")
    
    print(f"\nSignature coherence: {engine.coherence(signatures):.3f}")
    print(f"  (Note: 2 identical + 1 different = partial coherence)")
    
    # Final stats
    print("\n" + "-" * 70)
    print("FINAL ENGINE STATISTICS")
    print("-" * 70)
    stats = engine.get_stats()
    for key, value in stats.items():
        print(f"  {key}: {value}")


if __name__ == "__main__":
    demonstrate()
