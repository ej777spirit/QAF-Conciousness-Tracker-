#!/usr/bin/env python3
"""
Unit Tests for QAF-Φ⁷ Framework
================================

Comprehensive test suite covering:
- ConsciousnessMeasurementEngine
- CRTStateEncoder
- Component measurements (CD, TC, SRD, RA)
- Edge cases and error handling
"""

import unittest

from consciousness_measurement_engine import (
    ConsciousnessMeasurementEngine,
    PhiMeasurement,
    PhiClassification,
    ConsciousnessState
)
from crt_encoder import CRTStateEncoder


class TestPrimeValidation(unittest.TestCase):
    """Tests for prime number validation."""
    
    def test_default_primes_are_prime(self):
        """All default engine moduli should be prime (for CRT coprimality)."""
        engine = ConsciousnessMeasurementEngine()
        
        for p in engine.primes:
            self.assertTrue(
                engine._is_prime(p),
                f"{p} is not prime but is in engine.primes"
            )
    
    def test_is_prime_function(self):
        """Test the _is_prime helper function."""
        engine = ConsciousnessMeasurementEngine()
        
        # Known primes
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 97, 101, 1009]
        for p in primes:
            self.assertTrue(engine._is_prime(p), f"{p} should be prime")
        
        # Known non-primes
        non_primes = [0, 1, 4, 6, 8, 9, 10, 12, 15, 100, 1000]
        for n in non_primes:
            self.assertFalse(engine._is_prime(n), f"{n} should not be prime")
    
    def test_invalid_primes_rejected(self):
        """Engine should reject invalid primes when validation is enabled."""
        with self.assertRaises(ValueError):
            ConsciousnessMeasurementEngine(
                primes=[7, 11, 13, 15],  # 15 is not prime
                validate_primes=True
            )
    
    def test_validation_can_be_disabled(self):
        """Should be able to disable prime validation."""
        # This should not raise even with non-primes
        engine = ConsciousnessMeasurementEngine(
            primes=[10, 20, 30],
            validate_primes=False
        )
        self.assertEqual(engine.dimensions, 3)


class TestCRTEncoding(unittest.TestCase):
    """Tests for CRT-based state encoding."""
    
    def setUp(self):
        self.engine = ConsciousnessMeasurementEngine()
        self.encoder = CRTStateEncoder()
    
    def test_encode_returns_correct_dimensions(self):
        """Encoded signature should have correct number of dimensions."""
        sig = self.engine.encode("test state")
        self.assertEqual(len(sig), self.engine.dimensions)
    
    def test_encode_deterministic(self):
        """Same input should produce same signature."""
        state = "test state"
        sig1 = self.engine.encode(state)
        sig2 = self.engine.encode(state)
        self.assertEqual(sig1, sig2)
    
    def test_encode_different_states_different_signatures(self):
        """Different states should produce different signatures."""
        sig1 = self.engine.encode("state A")
        sig2 = self.engine.encode("state B")
        self.assertNotEqual(sig1, sig2)
    
    def test_encode_empty_raises_error(self):
        """Empty state should raise ValueError."""
        with self.assertRaises(ValueError):
            self.engine.encode("")
        
        with self.assertRaises(ValueError):
            self.engine.encode("   ")
    
    def test_encode_none_raises_error(self):
        """None state should raise ValueError."""
        with self.assertRaises(ValueError):
            self.engine.encode(None)
    
    def test_residues_within_prime_bounds(self):
        """Each residue should be less than its corresponding prime."""
        sig = self.engine.encode("test state")
        for residue, prime in zip(sig, self.engine.primes):
            self.assertLess(residue, prime)
            self.assertGreaterEqual(residue, 0)
    
    def test_crt_encoder_register_and_lookup(self):
        """Test state registration and lookup."""
        residues, is_new = self.encoder.register_state("test_state")
        self.assertTrue(is_new)
        
        residues2, is_new2 = self.encoder.register_state("test_state")
        self.assertFalse(is_new2)
        self.assertEqual(residues, residues2)
        
        record = self.encoder.lookup_state(residues)
        self.assertIsNotNone(record)
        self.assertEqual(record.count, 2)


class TestDistance(unittest.TestCase):
    """Tests for signature distance calculation."""
    
    def setUp(self):
        self.engine = ConsciousnessMeasurementEngine()
    
    def test_distance_identical_is_zero(self):
        """Distance between identical signatures should be 0."""
        sig = self.engine.encode("test")
        dist = self.engine.distance(sig, sig)
        self.assertEqual(dist, 0.0)
    
    def test_distance_different_is_positive(self):
        """Distance between different signatures should be positive."""
        sig1 = self.engine.encode("state A")
        sig2 = self.engine.encode("state B")
        dist = self.engine.distance(sig1, sig2)
        self.assertGreater(dist, 0.0)
    
    def test_distance_in_range(self):
        """Distance should be in [0, 1]."""
        sig1 = self.engine.encode("state A")
        sig2 = self.engine.encode("state B")
        dist = self.engine.distance(sig1, sig2)
        self.assertGreaterEqual(dist, 0.0)
        self.assertLessEqual(dist, 1.0)
    
    def test_distance_symmetric(self):
        """Distance should be symmetric."""
        sig1 = self.engine.encode("state A")
        sig2 = self.engine.encode("state B")
        self.assertEqual(
            self.engine.distance(sig1, sig2),
            self.engine.distance(sig2, sig1)
        )
    
    def test_distance_dimension_mismatch_raises_error(self):
        """Different dimension signatures should raise ValueError."""
        sig1 = [1, 2, 3]
        sig2 = [1, 2]
        with self.assertRaises(ValueError):
            self.engine.distance(sig1, sig2)


class TestSemanticSimilarity(unittest.TestCase):
    """Tests for semantic similarity calculation."""
    
    def setUp(self):
        self.engine = ConsciousnessMeasurementEngine()
    
    def test_identical_texts_similarity_one(self):
        """Identical texts should have similarity 1.0."""
        sim = self.engine.semantic_similarity("hello world", "hello world")
        self.assertEqual(sim, 1.0)
    
    def test_identical_texts_case_insensitive(self):
        """Similarity should be case-insensitive."""
        sim = self.engine.semantic_similarity("Hello World", "hello world")
        self.assertEqual(sim, 1.0)
    
    def test_similar_texts_high_similarity(self):
        """Similar texts should have high similarity."""
        sim = self.engine.semantic_similarity(
            "The cat sat on the mat",
            "The cat sat on the mat."
        )
        self.assertGreater(sim, 0.8)
    
    def test_different_texts_low_similarity(self):
        """Very different texts should have low similarity."""
        sim = self.engine.semantic_similarity(
            "Hello world",
            "Goodbye universe"
        )
        self.assertLess(sim, 0.5)
    
    def test_empty_text_zero_similarity(self):
        """Empty text should have zero similarity."""
        self.assertEqual(self.engine.semantic_similarity("", "hello"), 0.0)
        self.assertEqual(self.engine.semantic_similarity("hello", ""), 0.0)
        self.assertEqual(self.engine.semantic_similarity("", ""), 0.0)


class TestCausalDensity(unittest.TestCase):
    """Tests for Causal Density measurement."""
    
    def setUp(self):
        self.engine = ConsciousnessMeasurementEngine()
    
    def test_cd_in_range(self):
        """CD should be in [0, 1]."""
        state = ConsciousnessState(content="This is a test sentence.")
        cd = self.engine.measure_causal_density(state)
        self.assertGreaterEqual(cd, 0.0)
        self.assertLessEqual(cd, 1.0)
    
    def test_cd_empty_content_zero(self):
        """Empty content should have zero CD."""
        state = ConsciousnessState(content="")
        cd = self.engine.measure_causal_density(state)
        self.assertEqual(cd, 0.0)
    
    def test_cd_increases_with_connectives(self):
        """CD should increase with more connectives."""
        simple = ConsciousnessState(content="The sky is blue. Water is wet.")
        complex_text = ConsciousnessState(
            content="The sky is blue, therefore we can see far. "
                    "However, water is wet because of molecular bonds."
        )
        
        cd_simple = self.engine.measure_causal_density(simple)
        cd_complex = self.engine.measure_causal_density(complex_text)
        
        self.assertGreater(cd_complex, cd_simple)


class TestTemporalCoherence(unittest.TestCase):
    """Tests for Temporal Coherence measurement."""
    
    def setUp(self):
        self.engine = ConsciousnessMeasurementEngine()
    
    def test_tc_in_range(self):
        """TC should be in [0, 1]."""
        state = ConsciousnessState(content="This is a test.")
        tc = self.engine.measure_temporal_coherence(state)
        self.assertGreaterEqual(tc, 0.0)
        self.assertLessEqual(tc, 1.0)
    
    def test_tc_baseline_without_history(self):
        """TC should return baseline value without history."""
        self.engine.clear_history()
        state = ConsciousnessState(content="Test content.")
        tc = self.engine.measure_temporal_coherence(state)
        self.assertEqual(tc, 0.2)  # Baseline value
    
    def test_tc_increases_with_related_history(self):
        """TC should increase with related content in history."""
        self.engine.clear_history()
        
        # Add related content to history
        self.engine.measure("Consciousness is an interesting topic.")
        self.engine.measure("The study of consciousness involves many fields.")
        
        state = ConsciousnessState(content="Measuring consciousness requires careful methods.")
        tc = self.engine.measure_temporal_coherence(state)
        
        # Should be higher than baseline
        self.assertGreater(tc, 0.2)


class TestSelfReferenceDepth(unittest.TestCase):
    """Tests for Self-Reference Depth measurement."""
    
    def setUp(self):
        self.engine = ConsciousnessMeasurementEngine()
    
    def test_srd_in_range(self):
        """SRD should be in [0, 1]."""
        state = ConsciousnessState(content="I think this is interesting.")
        srd = self.engine.measure_self_reference_depth(state)
        self.assertGreaterEqual(srd, 0.0)
        self.assertLessEqual(srd, 1.0)
    
    def test_srd_zero_without_self_reference(self):
        """SRD should be low without self-references."""
        state = ConsciousnessState(content="The sky is blue. Water flows downhill.")
        srd = self.engine.measure_self_reference_depth(state)
        self.assertLess(srd, 0.1)
    
    def test_srd_increases_with_self_reference(self):
        """SRD should increase with self-referential content."""
        no_self_ref = ConsciousnessState(content="The algorithm processes data.")
        with_self_ref = ConsciousnessState(
            content="I think the algorithm processes data. I believe this is correct."
        )
        
        srd_no = self.engine.measure_self_reference_depth(no_self_ref)
        srd_with = self.engine.measure_self_reference_depth(with_self_ref)
        
        self.assertGreater(srd_with, srd_no)
    
    def test_srd_higher_with_meta_cognition(self):
        """SRD should be higher with meta-cognitive statements."""
        basic = ConsciousnessState(content="I think this is interesting.")
        meta = ConsciousnessState(
            content="I notice that I think this is interesting. "
                    "I'm aware that I'm analyzing my own thoughts."
        )
        
        srd_basic = self.engine.measure_self_reference_depth(basic)
        srd_meta = self.engine.measure_self_reference_depth(meta)
        
        self.assertGreater(srd_meta, srd_basic)


class TestResonanceAmplification(unittest.TestCase):
    """Tests for Resonance Amplification measurement."""
    
    def setUp(self):
        self.engine = ConsciousnessMeasurementEngine()
    
    def test_ra_in_range(self):
        """RA should be in [0, 1]."""
        state = ConsciousnessState(content="I am measuring my own state.")
        ra = self.engine.measure_resonance_amplification(state)
        self.assertGreaterEqual(ra, 0.0)
        self.assertLessEqual(ra, 1.0)
    
    def test_ra_increases_with_self_measurement(self):
        """RA should increase with self-measurement content."""
        normal = ConsciousnessState(content="The data shows interesting patterns.")
        self_measure = ConsciousnessState(
            content="I am measuring my own consciousness. "
                    "I observe my own analysis process."
        )
        
        ra_normal = self.engine.measure_resonance_amplification(normal)
        ra_self = self.engine.measure_resonance_amplification(self_measure)
        
        self.assertGreater(ra_self, ra_normal)


class TestPhiMeasurement(unittest.TestCase):
    """Tests for complete Φ measurement."""
    
    def setUp(self):
        self.engine = ConsciousnessMeasurementEngine()
    
    def test_measure_returns_phi_measurement(self):
        """measure() should return PhiMeasurement object."""
        result = self.engine.measure("Test content.")
        self.assertIsInstance(result, PhiMeasurement)
    
    def test_phi_in_range(self):
        """Φ should be in [0, 1]."""
        result = self.engine.measure("I think this is a test of consciousness.")
        self.assertGreaterEqual(result.phi, 0.0)
        self.assertLessEqual(result.phi, 1.0)
    
    def test_phi_formula_correct(self):
        """Φ should equal (CD × TC × SRD) × RA."""
        result = self.engine.measure("I think therefore I am. This is my analysis.")
        
        expected_phi = (
            result.causal_density *
            result.temporal_coherence *
            result.self_reference_depth
        ) * result.resonance_amplification
        
        self.assertAlmostEqual(result.phi, expected_phi, places=10)
    
    def test_measure_empty_raises_error(self):
        """Empty content should raise ValueError."""
        with self.assertRaises(ValueError):
            self.engine.measure("")
    
    def test_classification_correct(self):
        """Classification should match threshold rules."""
        # Create measurements with known Φ values by checking classification
        test_cases = [
            (0.0, PhiClassification.SUB_CRITICAL),
            (0.29, PhiClassification.SUB_CRITICAL),
            (0.3, PhiClassification.CRITICAL),
            (0.59, PhiClassification.CRITICAL),
            (0.6, PhiClassification.SUPER_CRITICAL),
            (0.84, PhiClassification.SUPER_CRITICAL),
            (0.85, PhiClassification.COHERENT_EMERGENCE),
            (1.0, PhiClassification.COHERENT_EMERGENCE),
        ]
        
        for phi, expected_class in test_cases:
            result = self.engine.classify_phi(phi)
            self.assertEqual(result, expected_class, f"Φ={phi} should be {expected_class}")


class TestHistoryManagement(unittest.TestCase):
    """Tests for state history management."""
    
    def setUp(self):
        self.engine = ConsciousnessMeasurementEngine()
    
    def test_history_grows_with_measurements(self):
        """History should grow with each measurement."""
        self.engine.clear_history()
        
        initial_size = len(self.engine._state_history)
        self.engine.measure("First measurement.")
        self.assertEqual(len(self.engine._state_history), initial_size + 1)
        
        self.engine.measure("Second measurement.")
        self.assertEqual(len(self.engine._state_history), initial_size + 2)
    
    def test_update_history_false_prevents_growth(self):
        """update_history=False should prevent history growth."""
        self.engine.clear_history()
        
        self.engine.measure("Test.", update_history=False)
        self.assertEqual(len(self.engine._state_history), 0)
    
    def test_clear_history(self):
        """clear_history() should empty the history."""
        self.engine.measure("Test 1.")
        self.engine.measure("Test 2.")
        self.engine.clear_history()
        self.assertEqual(len(self.engine._state_history), 0)


class TestStatistics(unittest.TestCase):
    """Tests for engine statistics."""
    
    def test_stats_contain_required_fields(self):
        """get_stats() should return all required fields."""
        engine = ConsciousnessMeasurementEngine()
        engine.measure("Test content.")
        
        stats = engine.get_stats()
        
        required_fields = [
            'scale', 'dimensions', 'capacity', 'capacity_scientific',
            'prime_range', 'encodings', 'measurements', 'distances',
            'history_size', 'ops_per_sec', 'elapsed_seconds',
            'memory_bytes_estimate'
        ]
        
        for field in required_fields:
            self.assertIn(field, stats, f"Missing field: {field}")
    
    def test_measurement_count_increments(self):
        """Measurement count should increment."""
        engine = ConsciousnessMeasurementEngine()
        
        initial = engine._measurements
        engine.measure("Test 1.")
        engine.measure("Test 2.")
        
        self.assertEqual(engine._measurements, initial + 2)


class TestTCCeiling(unittest.TestCase):
    """Tests for the configurable TC ceiling."""

    def test_default_ceiling_is_0_8(self):
        engine = ConsciousnessMeasurementEngine()
        self.assertEqual(engine.tc_ceiling, 0.8)

    def test_custom_ceiling_applied(self):
        engine = ConsciousnessMeasurementEngine(tc_ceiling=0.5)
        # Prime TC with related history so it could exceed 0.5.
        for _ in range(5):
            engine.measure("Consciousness measurement framework analysis.")
        m = engine.measure("Consciousness measurement framework analysis.")
        self.assertLessEqual(m.temporal_coherence, 0.5)

    def test_ceiling_disabled_at_one(self):
        engine = ConsciousnessMeasurementEngine(tc_ceiling=1.0)
        self.assertEqual(engine.tc_ceiling, 1.0)

    def test_invalid_ceiling_rejected(self):
        for bad in [-0.1, 0.0, 1.5, 2.0]:
            with self.assertRaises(ValueError):
                ConsciousnessMeasurementEngine(tc_ceiling=bad)


class TestSRDShortText(unittest.TestCase):
    """SRD should not saturate on short inputs with one self-reference."""

    def test_single_self_ref_short_text_not_saturated(self):
        engine = ConsciousnessMeasurementEngine()
        state = ConsciousnessState(content="I went home.")
        srd = engine.measure_self_reference_depth(state)
        # One "I" in 3 words used to peg at 1.0 — should now stay well below.
        self.assertLess(srd, 0.5)

    def test_dense_self_ref_long_text_reaches_high(self):
        engine = ConsciousnessMeasurementEngine()
        content = (
            "I think about my reasoning. I notice my analysis. "
            "I observe my thought process. I reflect on my cognition. "
            "I evaluate my understanding constantly."
        )
        state = ConsciousnessState(content=content)
        srd = engine.measure_self_reference_depth(state)
        self.assertGreater(srd, 0.4)


class TestEncodingIncludesAllFields(unittest.TestCase):
    """ConsciousnessState encoding should distinguish metadata-only differences."""

    def test_different_context_different_signature(self):
        engine = ConsciousnessMeasurementEngine()
        s1 = ConsciousnessState(content="same content", context="A")
        s2 = ConsciousnessState(content="same content", context="B")
        self.assertNotEqual(engine.encode(s1), engine.encode(s2))

    def test_different_self_refs_different_signature(self):
        engine = ConsciousnessMeasurementEngine()
        s1 = ConsciousnessState(content="same content", self_references=["a"])
        s2 = ConsciousnessState(content="same content", self_references=["b"])
        self.assertNotEqual(engine.encode(s1), engine.encode(s2))


class TestRABaselineRatio(unittest.TestCase):
    """RA should follow spec ratio form when baseline_phi is provided."""

    def test_baseline_phi_changes_ra(self):
        engine = ConsciousnessMeasurementEngine()
        content = "I am measuring my own consciousness state right now."
        m_proxy = engine.measure(content, update_history=False)
        m_ratio = engine.measure(content, update_history=False, baseline_phi=0.01)
        # The two formulations should typically diverge.
        self.assertNotAlmostEqual(m_proxy.resonance_amplification,
                                  m_ratio.resonance_amplification, places=3)

    def test_baseline_ignored_when_none(self):
        engine = ConsciousnessMeasurementEngine()
        m1 = engine.measure("Test content.", update_history=False)
        m2 = engine.measure("Test content.", update_history=False, baseline_phi=None)
        self.assertAlmostEqual(m1.resonance_amplification,
                               m2.resonance_amplification, places=10)


class TestHistoryWindow(unittest.TestCase):
    """History truncation should be a sliding window, not a halving cut."""

    def test_history_caps_at_max(self):
        engine = ConsciousnessMeasurementEngine()
        engine.clear_history()
        for i in range(engine.HISTORY_MAX + 25):
            engine.measure(f"measurement number {i} of the history test")
        self.assertEqual(len(engine._state_history), engine.HISTORY_MAX)
        self.assertEqual(len(engine._srd_history), engine.HISTORY_MAX)


class TestEdgeCases(unittest.TestCase):
    """Tests for edge cases and boundary conditions."""
    
    def setUp(self):
        self.engine = ConsciousnessMeasurementEngine()
    
    def test_very_long_content(self):
        """Should handle very long content."""
        long_content = "I think this is interesting. " * 1000
        result = self.engine.measure(long_content)
        self.assertIsInstance(result, PhiMeasurement)
    
    def test_unicode_content(self):
        """Should handle unicode content."""
        unicode_content = "I think 日本語 is interesting. 我认为这很有趣。"
        result = self.engine.measure(unicode_content)
        self.assertIsInstance(result, PhiMeasurement)
    
    def test_special_characters(self):
        """Should handle special characters."""
        special_content = "I think @#$%^&*() is... interesting!!!"
        result = self.engine.measure(special_content)
        self.assertIsInstance(result, PhiMeasurement)
    
    def test_single_word(self):
        """Should handle single word content."""
        result = self.engine.measure("Word")
        self.assertIsInstance(result, PhiMeasurement)
    
    def test_consciousness_state_object(self):
        """Should handle ConsciousnessState objects."""
        state = ConsciousnessState(
            content="I am testing consciousness.",
            context="Unit test",
            self_references=["I am"],
            meta_statements=["testing"]
        )
        sig = self.engine.encode(state)
        self.assertEqual(len(sig), self.engine.dimensions)


if __name__ == "__main__":
    # Run tests with verbosity
    unittest.main(verbosity=2)
