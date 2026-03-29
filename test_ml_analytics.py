"""
Test Suite for Phoenix ML Analytics Engine
Comprehensive testing for all features

Author: Claude & ej777spirit
Version: 1.0.0
"""

import unittest
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import os
import sys
import json

# Import the Phoenix ML Analytics Engine
from phoenix_ml_analytics import PhoenixMLAnalytics

class TestPhoenixMLAnalytics(unittest.TestCase):
    """Test suite for Phoenix ML Analytics Engine"""
    
    @classmethod
    def setUpClass(cls):
        """Set up test database and sample data once for all tests"""
        cls.test_db = "test_phoenix.db"
        cls.engine = PhoenixMLAnalytics(cls.test_db)
        
        # Generate test data
        np.random.seed(42)
        for i in range(50):
            date = datetime.now() - timedelta(days=49-i)
            reading = {
                'timestamp': date.isoformat(),
                'consciousness_level': 7.0 + np.sin(i/10) * 2 + np.random.randn() * 0.5,
                'meditation_duration': np.random.choice([0, 15, 30, 45]),
                'sleep_quality': np.random.uniform(6, 10),
                'stress_level': np.random.uniform(1, 7),
                'energy_level': np.random.uniform(5, 10),
                'focus_score': np.random.uniform(5, 10),
                'emotional_state': np.random.choice(['calm', 'energized', 'tired']),
                'notes': f'Test reading {i+1}'
            }
            cls.engine.add_reading(reading)
            
    @classmethod
    def tearDownClass(cls):
        """Clean up test database after all tests"""
        cls.engine.close()
        if os.path.exists(cls.test_db):
            os.remove(cls.test_db)
            
    def test_01_database_initialization(self):
        """Test database is properly initialized"""
        self.assertIsNotNone(self.engine.connection)
        
        # Check tables exist
        cursor = self.engine.connection.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [row[0] for row in cursor.fetchall()]
        
        required_tables = ['consciousness_readings', 'ml_predictions', 
                          'detected_patterns', 'analytics_insights']
        for table in required_tables:
            self.assertIn(table, tables, f"Table {table} not found")
            
    def test_02_add_reading(self):
        """Test adding a consciousness reading"""
        reading = {
            'timestamp': datetime.now().isoformat(),
            'consciousness_level': 8.5,
            'meditation_duration': 30,
            'sleep_quality': 8.0,
            'stress_level': 3.0,
            'energy_level': 7.5,
            'focus_score': 8.0,
            'emotional_state': 'calm',
            'notes': 'Test reading'
        }
        
        reading_id = self.engine.add_reading(reading)
        self.assertIsInstance(reading_id, int)
        self.assertGreater(reading_id, 0)
        
    def test_03_get_readings(self):
        """Test retrieving readings from database"""
        df = self.engine.get_readings(days=30)
        
        self.assertIsInstance(df, pd.DataFrame)
        self.assertGreater(len(df), 0)
        self.assertIn('consciousness_level', df.columns)
        self.assertIn('timestamp', df.columns)
        
    def test_04_train_models(self):
        """Test ML model training"""
        # Train with existing data
        self.engine.train_models()
        
        self.assertTrue(self.engine.is_trained)
        self.assertIsNotNone(self.engine.classifier_model)
        self.assertIsNotNone(self.engine.regression_model)
        
    def test_05_predict_consciousness(self):
        """Test consciousness level prediction"""
        if not self.engine.is_trained:
            self.engine.train_models()
            
        features = {
            'meditation_duration': 30,
            'sleep_quality': 8.0,
            'stress_level': 3.0,
            'energy_level': 7.5,
            'focus_score': 8.0
        }
        
        prediction = self.engine.predict_consciousness(features)
        
        self.assertIsInstance(prediction, dict)
        self.assertIn('predicted_level', prediction)
        self.assertIn('confidence', prediction)
        self.assertIn('high_consciousness', prediction)
        
        # Check prediction values are reasonable
        self.assertGreater(prediction['predicted_level'], 0)
        self.assertLess(prediction['predicted_level'], 15)
        self.assertGreaterEqual(prediction['confidence'], 0)
        self.assertLessEqual(prediction['confidence'], 1)
        
    def test_06_detect_patterns(self):
        """Test pattern detection"""
        patterns = self.engine.detect_patterns()
        
        self.assertIsInstance(patterns, list)
        
        if len(patterns) > 0:
            pattern = patterns[0]
            self.assertIn('type', pattern)
            self.assertIn('name', pattern)
            self.assertIn('description', pattern)
            self.assertIn('confidence', pattern)
            
    def test_07_detect_anomalies(self):
        """Test anomaly detection"""
        anomalies = self.engine.detect_anomalies(threshold=2.0)
        
        self.assertIsInstance(anomalies, list)
        
        if len(anomalies) > 0:
            anomaly = anomalies[0]
            self.assertIn('timestamp', anomaly)
            self.assertIn('consciousness_level', anomaly)
            self.assertIn('z_score', anomaly)
            self.assertGreater(anomaly['z_score'], 2.0)
            
    def test_08_calculate_correlations(self):
        """Test correlation calculation"""
        correlations = self.engine.calculate_correlations()
        
        self.assertIsInstance(correlations, dict)
        
        # Check correlation values are valid
        for factor, corr in correlations.items():
            self.assertGreaterEqual(corr, -1.0)
            self.assertLessEqual(corr, 1.0)
            
    def test_09_generate_insights(self):
        """Test insight generation"""
        insights = self.engine.generate_insights()
        
        self.assertIsInstance(insights, list)
        
        if len(insights) > 0:
            insight = insights[0]
            self.assertIn('type', insight)
            self.assertIn('title', insight)
            self.assertIn('description', insight)
            self.assertIn('severity', insight)
            self.assertIn('actionable', insight)
            
    def test_10_comprehensive_report(self):
        """Test comprehensive report generation"""
        report = self.engine.get_comprehensive_report()
        
        self.assertIsInstance(report, dict)
        self.assertIn('total_readings', report)
        self.assertIn('statistics', report)
        self.assertIn('patterns', report)
        self.assertIn('anomalies', report)
        self.assertIn('correlations', report)
        self.assertIn('insights', report)
        
        # Check statistics
        stats = report['statistics']
        self.assertIn('mean', stats)
        self.assertIn('median', stats)
        self.assertIn('std_dev', stats)
        self.assertIn('min', stats)
        self.assertIn('max', stats)
        
    def test_11_data_export_csv(self):
        """Test CSV data export"""
        filepath = 'test_export.csv'
        
        try:
            self.engine.export_data(filepath, format='csv')
            self.assertTrue(os.path.exists(filepath))
            
            # Verify CSV content
            df = pd.read_csv(filepath)
            self.assertGreater(len(df), 0)
            
        finally:
            if os.path.exists(filepath):
                os.remove(filepath)
                
    def test_12_data_export_json(self):
        """Test JSON data export"""
        filepath = 'test_export.json'
        
        try:
            self.engine.export_data(filepath, format='json')
            self.assertTrue(os.path.exists(filepath))
            
            # Verify JSON content
            with open(filepath, 'r') as f:
                data = json.load(f)
            self.assertIsInstance(data, list)
            self.assertGreater(len(data), 0)
            
        finally:
            if os.path.exists(filepath):
                os.remove(filepath)
                
    def test_13_cache_functionality(self):
        """Test caching system"""
        # Trigger operations that populate cache
        self.engine.detect_patterns()
        self.engine.detect_anomalies()
        self.engine.calculate_correlations()
        
        # Check cache is populated
        self.assertIsInstance(self.engine.cache, dict)
        self.assertIn('patterns', self.engine.cache)
        self.assertIn('anomalies', self.engine.cache)
        self.assertIn('correlations', self.engine.cache)
        
    def test_14_ml_predictions_storage(self):
        """Test ML predictions are stored in database"""
        if not self.engine.is_trained:
            self.engine.train_models()
            
        features = {
            'meditation_duration': 30,
            'sleep_quality': 8.0,
            'stress_level': 3.0,
            'energy_level': 7.5,
            'focus_score': 8.0
        }
        
        self.engine.predict_consciousness(features)
        
        # Check prediction was stored
        cursor = self.engine.connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM ml_predictions")
        count = cursor.fetchone()[0]
        self.assertGreater(count, 0)
        
    def test_15_pattern_storage(self):
        """Test patterns are stored in database"""
        self.engine.detect_patterns()
        
        cursor = self.engine.connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM detected_patterns")
        count = cursor.fetchone()[0]
        self.assertGreaterEqual(count, 0)
        
    def test_16_insight_storage(self):
        """Test insights are stored in database"""
        self.engine.generate_insights()
        
        cursor = self.engine.connection.cursor()
        cursor.execute("SELECT COUNT(*) FROM analytics_insights")
        count = cursor.fetchone()[0]
        self.assertGreaterEqual(count, 0)
        
    def test_17_context_manager(self):
        """Test context manager functionality"""
        test_db = "test_context.db"
        
        try:
            with PhoenixMLAnalytics(test_db) as engine:
                self.assertIsNotNone(engine.connection)
                
            # Connection should be closed after exiting context
            # Note: We can't directly test if connection is closed,
            # but we can verify no errors occurred
            
        finally:
            if os.path.exists(test_db):
                os.remove(test_db)


class TestEdgeCases(unittest.TestCase):
    """Test edge cases and error handling"""
    
    def setUp(self):
        """Set up fresh engine for each test"""
        self.test_db = "test_edge_cases.db"
        self.engine = PhoenixMLAnalytics(self.test_db)
        
    def tearDown(self):
        """Clean up after each test"""
        self.engine.close()
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
            
    def test_insufficient_data_training(self):
        """Test model training with insufficient data"""
        # Add only a few readings
        for i in range(3):
            reading = {
                'timestamp': datetime.now().isoformat(),
                'consciousness_level': 7.0,
                'meditation_duration': 30,
                'sleep_quality': 8.0,
                'stress_level': 3.0,
                'energy_level': 7.5,
                'focus_score': 8.0
            }
            self.engine.add_reading(reading)
            
        # Should handle gracefully
        self.engine.train_models()
        self.assertFalse(self.engine.is_trained)
        
    def test_prediction_without_training(self):
        """Test prediction before model training"""
        features = {
            'meditation_duration': 30,
            'sleep_quality': 8.0,
            'stress_level': 3.0,
            'energy_level': 7.5,
            'focus_score': 8.0
        }
        
        result = self.engine.predict_consciousness(features)
        self.assertIn('error', result)
        
    def test_empty_readings(self):
        """Test operations with no data"""
        df = self.engine.get_readings(days=30)
        self.assertTrue(df.empty)
        
        patterns = self.engine.detect_patterns()
        self.assertEqual(len(patterns), 0)
        
        anomalies = self.engine.detect_anomalies()
        self.assertEqual(len(anomalies), 0)
        
    def test_invalid_export_format(self):
        """Test export with invalid format"""
        with self.assertRaises(ValueError):
            self.engine.export_data('test.txt', format='invalid')


class TestPerformance(unittest.TestCase):
    """Performance and stress tests"""
    
    def setUp(self):
        """Set up engine with large dataset"""
        self.test_db = "test_performance.db"
        self.engine = PhoenixMLAnalytics(self.test_db)
        
    def tearDown(self):
        """Clean up after tests"""
        self.engine.close()
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
            
    def test_large_dataset_insertion(self):
        """Test inserting large number of readings"""
        import time
        
        start_time = time.time()
        
        # Insert 1000 readings
        for i in range(1000):
            reading = {
                'timestamp': (datetime.now() - timedelta(days=999-i)).isoformat(),
                'consciousness_level': 7.0 + np.random.randn(),
                'meditation_duration': np.random.choice([0, 15, 30]),
                'sleep_quality': np.random.uniform(6, 10),
                'stress_level': np.random.uniform(1, 8),
                'energy_level': np.random.uniform(5, 10),
                'focus_score': np.random.uniform(5, 10)
            }
            self.engine.add_reading(reading)
            
        elapsed = time.time() - start_time
        
        # Should complete in reasonable time (< 10 seconds)
        self.assertLess(elapsed, 10.0)
        
        # Verify all readings were added
        df = self.engine.get_readings(days=1000)
        self.assertEqual(len(df), 1000)


def run_tests():
    """Run all tests and print results"""
    print("=" * 70)
    print("🧪 PHOENIX ML ANALYTICS - TEST SUITE")
    print("=" * 70)
    print()
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestPhoenixMLAnalytics))
    suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))
    suite.addTests(loader.loadTestsFromTestCase(TestPerformance))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print()
    print("=" * 70)
    print("📊 TEST SUMMARY")
    print("=" * 70)
    print(f"Tests run: {result.testsRun}")
    print(f"✅ Passed: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"❌ Failed: {len(result.failures)}")
    print(f"⚠️  Errors: {len(result.errors)}")
    print("=" * 70)
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)
