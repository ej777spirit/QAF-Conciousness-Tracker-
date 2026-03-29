"""
Phoenix ML Analytics Engine
ML-Powered Consciousness Tracking with Database & Analytics
For QAF Consciousness Tracker

Author: Claude & ej777spirit
Version: 1.0.0
License: MIT
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional, Any
import json
import sqlite3
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# ML Imports
try:
    from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
    from sklearn.preprocessing import StandardScaler
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import classification_report, mean_squared_error
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False
    print("Warning: scikit-learn not available. ML features will be limited.")


class PhoenixMLAnalytics:
    """
    Advanced ML-powered analytics engine for consciousness tracking.
    
    Features:
    - Pattern recognition and anomaly detection
    - Predictive modeling for consciousness states
    - Multi-dimensional correlation analysis
    - Database-backed persistent storage
    - Real-time analytics and insights
    """
    
    def __init__(self, db_path: str = "phoenix_analytics.db"):
        """
        Initialize the Phoenix ML Analytics Engine.
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self.connection = None
        self.scaler = StandardScaler() if SKLEARN_AVAILABLE else None
        self.classifier_model = None
        self.regression_model = None
        self.is_trained = False
        
        # Initialize database
        self._init_database()
        
        # Analytics cache
        self.cache = {
            'patterns': [],
            'anomalies': [],
            'predictions': [],
            'correlations': {}
        }
        
    def _init_database(self):
        """Initialize SQLite database with required tables."""
        self.connection = sqlite3.connect(self.db_path)
        cursor = self.connection.cursor()
        
        # Consciousness readings table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS consciousness_readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                consciousness_level REAL NOT NULL,
                meditation_duration INTEGER,
                sleep_quality REAL,
                stress_level REAL,
                energy_level REAL,
                focus_score REAL,
                emotional_state TEXT,
                notes TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # ML predictions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS ml_predictions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                prediction_type TEXT NOT NULL,
                predicted_value REAL,
                confidence REAL,
                actual_value REAL,
                accuracy REAL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Pattern detection table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS detected_patterns (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pattern_type TEXT NOT NULL,
                pattern_name TEXT,
                start_timestamp TEXT,
                end_timestamp TEXT,
                confidence REAL,
                description TEXT,
                metadata TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Analytics insights table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS analytics_insights (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                insight_type TEXT NOT NULL,
                title TEXT,
                description TEXT,
                severity TEXT,
                actionable BOOLEAN,
                metadata TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        self.connection.commit()
        
    def add_reading(self, data: Dict[str, Any]) -> int:
        """
        Add a consciousness reading to the database.
        
        Args:
            data: Dictionary containing reading data
            
        Returns:
            Reading ID
        """
        cursor = self.connection.cursor()
        
        cursor.execute("""
            INSERT INTO consciousness_readings 
            (timestamp, consciousness_level, meditation_duration, sleep_quality,
             stress_level, energy_level, focus_score, emotional_state, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data.get('timestamp', datetime.now().isoformat()),
            data['consciousness_level'],
            data.get('meditation_duration', 0),
            data.get('sleep_quality', 0.0),
            data.get('stress_level', 0.0),
            data.get('energy_level', 0.0),
            data.get('focus_score', 0.0),
            data.get('emotional_state', ''),
            data.get('notes', '')
        ))
        
        self.connection.commit()
        return cursor.lastrowid
        
    def get_readings(self, days: int = 30) -> pd.DataFrame:
        """
        Retrieve consciousness readings from database.
        
        Args:
            days: Number of days to retrieve
            
        Returns:
            DataFrame with readings
        """
        query = """
            SELECT * FROM consciousness_readings
            WHERE timestamp >= datetime('now', '-{} days')
            ORDER BY timestamp DESC
        """.format(days)
        
        df = pd.read_sql_query(query, self.connection)
        if not df.empty:
            df['timestamp'] = pd.to_datetime(df['timestamp'])
        return df
        
    def train_models(self, df: Optional[pd.DataFrame] = None):
        """
        Train ML models on historical data.
        
        Args:
            df: Optional DataFrame, otherwise loads from database
        """
        if not SKLEARN_AVAILABLE:
            print("ML training requires scikit-learn")
            return
            
        if df is None:
            df = self.get_readings(days=90)
            
        if len(df) < 50:
            print("Insufficient data for training (need at least 50 readings)")
            return
            
        # Prepare features
        features = ['meditation_duration', 'sleep_quality', 'stress_level', 
                   'energy_level', 'focus_score']
        
        X = df[features].fillna(0).values
        y_class = (df['consciousness_level'] > df['consciousness_level'].median()).astype(int)
        y_reg = df['consciousness_level'].values
        
        # Split data
        X_train, X_test, y_class_train, y_class_test = train_test_split(
            X, y_class, test_size=0.2, random_state=42
        )
        _, _, y_reg_train, y_reg_test = train_test_split(
            X, y_reg, test_size=0.2, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train classifier (high vs low consciousness)
        self.classifier_model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.classifier_model.fit(X_train_scaled, y_class_train)
        
        # Train regressor (consciousness level prediction)
        self.regression_model = GradientBoostingRegressor(n_estimators=100, random_state=42)
        self.regression_model.fit(X_train_scaled, y_reg_train)
        
        # Evaluate
        class_score = self.classifier_model.score(X_test_scaled, y_class_test)
        reg_predictions = self.regression_model.predict(X_test_scaled)
        reg_rmse = np.sqrt(mean_squared_error(y_reg_test, reg_predictions))
        
        print(f"✅ Models trained successfully!")
        print(f"   Classification accuracy: {class_score:.2%}")
        print(f"   Regression RMSE: {reg_rmse:.3f}")
        
        self.is_trained = True
        
    def predict_consciousness(self, features: Dict[str, float]) -> Dict[str, Any]:
        """
        Predict consciousness level based on input features.
        
        Args:
            features: Dictionary with feature values
            
        Returns:
            Dictionary with predictions and confidence
        """
        if not self.is_trained:
            return {
                'error': 'Models not trained yet. Call train_models() first.',
                'predicted_level': None,
                'confidence': 0.0
            }
            
        # Prepare feature vector
        feature_names = ['meditation_duration', 'sleep_quality', 'stress_level',
                        'energy_level', 'focus_score']
        X = np.array([[features.get(f, 0.0) for f in feature_names]])
        X_scaled = self.scaler.transform(X)
        
        # Make predictions
        class_pred = self.classifier_model.predict(X_scaled)[0]
        class_proba = self.classifier_model.predict_proba(X_scaled)[0]
        reg_pred = self.regression_model.predict(X_scaled)[0]
        
        # Store prediction
        cursor = self.connection.cursor()
        cursor.execute("""
            INSERT INTO ml_predictions 
            (timestamp, prediction_type, predicted_value, confidence)
            VALUES (?, ?, ?, ?)
        """, (
            datetime.now().isoformat(),
            'consciousness_level',
            float(reg_pred),
            float(max(class_proba))
        ))
        self.connection.commit()
        
        return {
            'predicted_level': float(reg_pred),
            'high_consciousness': bool(class_pred),
            'confidence': float(max(class_proba)),
            'class_probabilities': {
                'low': float(class_proba[0]),
                'high': float(class_proba[1])
            }
        }
        
    def detect_patterns(self, df: Optional[pd.DataFrame] = None) -> List[Dict[str, Any]]:
        """
        Detect patterns in consciousness data.
        
        Args:
            df: Optional DataFrame, otherwise loads from database
            
        Returns:
            List of detected patterns
        """
        if df is None:
            df = self.get_readings(days=30)
            
        if len(df) < 7:
            return []
            
        patterns = []
        
        # 1. Time-of-day patterns
        df['hour'] = df['timestamp'].dt.hour
        hourly_avg = df.groupby('hour')['consciousness_level'].mean()
        peak_hour = hourly_avg.idxmax()
        low_hour = hourly_avg.idxmin()
        
        if hourly_avg[peak_hour] - hourly_avg[low_hour] > 2.0:
            patterns.append({
                'type': 'temporal',
                'name': 'Daily Peak Pattern',
                'description': f'Peak consciousness at {peak_hour}:00, lowest at {low_hour}:00',
                'confidence': 0.85,
                'metadata': {
                    'peak_hour': int(peak_hour),
                    'low_hour': int(low_hour),
                    'difference': float(hourly_avg[peak_hour] - hourly_avg[low_hour])
                }
            })
            
        # 2. Meditation impact pattern
        if df['meditation_duration'].std() > 0:
            med_correlation = df[['meditation_duration', 'consciousness_level']].corr().iloc[0, 1]
            if abs(med_correlation) > 0.5:
                patterns.append({
                    'type': 'correlation',
                    'name': 'Meditation Impact',
                    'description': f'Meditation shows {"positive" if med_correlation > 0 else "negative"} correlation ({med_correlation:.2f})',
                    'confidence': abs(med_correlation),
                    'metadata': {
                        'correlation': float(med_correlation),
                        'avg_duration': float(df['meditation_duration'].mean())
                    }
                })
                
        # 3. Trend pattern
        if len(df) >= 14:
            recent = df.head(7)['consciousness_level'].mean()
            older = df.tail(7)['consciousness_level'].mean()
            change = recent - older
            
            if abs(change) > 1.0:
                patterns.append({
                    'type': 'trend',
                    'name': 'Recent Trend',
                    'description': f'Consciousness {"increasing" if change > 0 else "decreasing"} by {abs(change):.1f} points',
                    'confidence': 0.75,
                    'metadata': {
                        'change': float(change),
                        'recent_avg': float(recent),
                        'older_avg': float(older)
                    }
                })
                
        # Store patterns in database
        cursor = self.connection.cursor()
        for pattern in patterns:
            cursor.execute("""
                INSERT INTO detected_patterns
                (pattern_type, pattern_name, confidence, description, metadata)
                VALUES (?, ?, ?, ?, ?)
            """, (
                pattern['type'],
                pattern['name'],
                pattern['confidence'],
                pattern['description'],
                json.dumps(pattern['metadata'])
            ))
        self.connection.commit()
        
        self.cache['patterns'] = patterns
        return patterns
        
    def detect_anomalies(self, df: Optional[pd.DataFrame] = None, threshold: float = 2.0) -> List[Dict[str, Any]]:
        """
        Detect anomalies in consciousness readings.
        
        Args:
            df: Optional DataFrame, otherwise loads from database
            threshold: Z-score threshold for anomaly detection
            
        Returns:
            List of detected anomalies
        """
        if df is None:
            df = self.get_readings(days=30)
            
        if len(df) < 10:
            return []
            
        anomalies = []
        
        # Calculate z-scores
        df['z_score'] = np.abs((df['consciousness_level'] - df['consciousness_level'].mean()) / 
                               df['consciousness_level'].std())
        
        # Find anomalies
        anomaly_df = df[df['z_score'] > threshold].copy()
        
        for _, row in anomaly_df.iterrows():
            anomalies.append({
                'timestamp': row['timestamp'].isoformat(),
                'consciousness_level': float(row['consciousness_level']),
                'z_score': float(row['z_score']),
                'type': 'statistical',
                'severity': 'high' if row['z_score'] > 3.0 else 'medium',
                'description': f"Unusual reading: {row['consciousness_level']:.1f} (z-score: {row['z_score']:.2f})"
            })
            
        self.cache['anomalies'] = anomalies
        return anomalies
        
    def calculate_correlations(self, df: Optional[pd.DataFrame] = None) -> Dict[str, float]:
        """
        Calculate correlations between different factors.
        
        Args:
            df: Optional DataFrame, otherwise loads from database
            
        Returns:
            Dictionary of correlation coefficients
        """
        if df is None:
            df = self.get_readings(days=30)
            
        if len(df) < 10:
            return {}
            
        factors = ['meditation_duration', 'sleep_quality', 'stress_level',
                  'energy_level', 'focus_score']
        
        correlations = {}
        for factor in factors:
            if factor in df.columns and df[factor].std() > 0:
                corr = df[['consciousness_level', factor]].corr().iloc[0, 1]
                correlations[factor] = float(corr)
                
        self.cache['correlations'] = correlations
        return correlations
        
    def generate_insights(self, df: Optional[pd.DataFrame] = None) -> List[Dict[str, Any]]:
        """
        Generate actionable insights from data.
        
        Args:
            df: Optional DataFrame, otherwise loads from database
            
        Returns:
            List of insights
        """
        if df is None:
            df = self.get_readings(days=30)
            
        insights = []
        
        if len(df) < 7:
            return insights
            
        # Calculate correlations
        correlations = self.calculate_correlations(df)
        
        # Insight 1: Strong positive correlations
        for factor, corr in correlations.items():
            if corr > 0.6:
                insights.append({
                    'type': 'correlation',
                    'title': f'Strong Link: {factor.replace("_", " ").title()}',
                    'description': f'Your {factor.replace("_", " ")} shows strong positive correlation ({corr:.2f}) with consciousness levels.',
                    'severity': 'info',
                    'actionable': True,
                    'metadata': {'factor': factor, 'correlation': corr}
                })
                
        # Insight 2: Strong negative correlations
        for factor, corr in correlations.items():
            if corr < -0.6:
                insights.append({
                    'type': 'correlation',
                    'title': f'Warning: {factor.replace("_", " ").title()} Impact',
                    'description': f'Your {factor.replace("_", " ")} shows negative correlation ({corr:.2f}) with consciousness levels.',
                    'severity': 'warning',
                    'actionable': True,
                    'metadata': {'factor': factor, 'correlation': corr}
                })
                
        # Insight 3: Consistency check
        std_dev = df['consciousness_level'].std()
        if std_dev > 3.0:
            insights.append({
                'type': 'variability',
                'title': 'High Variability Detected',
                'description': f'Your consciousness levels vary significantly (σ={std_dev:.2f}). Consider identifying stabilizing factors.',
                'severity': 'warning',
                'actionable': True,
                'metadata': {'std_dev': float(std_dev)}
            })
        elif std_dev < 1.0:
            insights.append({
                'type': 'variability',
                'title': 'Excellent Consistency',
                'description': f'Your consciousness levels are very consistent (σ={std_dev:.2f}).',
                'severity': 'success',
                'actionable': False,
                'metadata': {'std_dev': float(std_dev)}
            })
            
        # Insight 4: Trend analysis
        if len(df) >= 14:
            recent_avg = df.head(7)['consciousness_level'].mean()
            older_avg = df.tail(7)['consciousness_level'].mean()
            change = recent_avg - older_avg
            
            if change > 1.5:
                insights.append({
                    'type': 'trend',
                    'title': '📈 Upward Trend',
                    'description': f'Your consciousness has increased by {change:.1f} points over the past week!',
                    'severity': 'success',
                    'actionable': False,
                    'metadata': {'change': float(change)}
                })
            elif change < -1.5:
                insights.append({
                    'type': 'trend',
                    'title': '📉 Downward Trend',
                    'description': f'Your consciousness has decreased by {abs(change):.1f} points. Consider reviewing your practices.',
                    'severity': 'warning',
                    'actionable': True,
                    'metadata': {'change': float(change)}
                })
                
        # Store insights in database
        cursor = self.connection.cursor()
        for insight in insights:
            cursor.execute("""
                INSERT INTO analytics_insights
                (insight_type, title, description, severity, actionable, metadata)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                insight['type'],
                insight['title'],
                insight['description'],
                insight['severity'],
                insight['actionable'],
                json.dumps(insight.get('metadata', {}))
            ))
        self.connection.commit()
        
        return insights
        
    def get_comprehensive_report(self) -> Dict[str, Any]:
        """
        Generate a comprehensive analytics report.
        
        Returns:
            Complete report with all analytics
        """
        df = self.get_readings(days=30)
        
        if len(df) < 5:
            return {
                'error': 'Insufficient data for comprehensive report',
                'readings_count': len(df)
            }
            
        report = {
            'period': '30 days',
            'total_readings': len(df),
            'date_range': {
                'start': df['timestamp'].min().isoformat(),
                'end': df['timestamp'].max().isoformat()
            },
            'statistics': {
                'mean': float(df['consciousness_level'].mean()),
                'median': float(df['consciousness_level'].median()),
                'std_dev': float(df['consciousness_level'].std()),
                'min': float(df['consciousness_level'].min()),
                'max': float(df['consciousness_level'].max()),
                'range': float(df['consciousness_level'].max() - df['consciousness_level'].min())
            },
            'patterns': self.detect_patterns(df),
            'anomalies': self.detect_anomalies(df),
            'correlations': self.calculate_correlations(df),
            'insights': self.generate_insights(df),
            'predictions': None
        }
        
        # Add predictions if models are trained
        if self.is_trained:
            latest = df.iloc[0]
            features = {
                'meditation_duration': latest['meditation_duration'],
                'sleep_quality': latest['sleep_quality'],
                'stress_level': latest['stress_level'],
                'energy_level': latest['energy_level'],
                'focus_score': latest['focus_score']
            }
            report['predictions'] = self.predict_consciousness(features)
            
        return report
        
    def export_data(self, filepath: str, format: str = 'csv'):
        """
        Export data to file.
        
        Args:
            filepath: Output file path
            format: Export format ('csv', 'json', 'excel')
        """
        df = self.get_readings(days=365)
        
        if format == 'csv':
            df.to_csv(filepath, index=False)
        elif format == 'json':
            df.to_json(filepath, orient='records', date_format='iso')
        elif format == 'excel':
            df.to_excel(filepath, index=False)
        else:
            raise ValueError(f"Unsupported format: {format}")
            
        print(f"✅ Data exported to {filepath}")
        
    def close(self):
        """Close database connection."""
        if self.connection:
            self.connection.close()
            
    def __enter__(self):
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


# Example usage and demonstration
if __name__ == "__main__":
    print("=" * 60)
    print("🔥 PHOENIX ML ANALYTICS ENGINE")
    print("=" * 60)
    print()
    
    # Initialize engine
    engine = PhoenixMLAnalytics("demo_phoenix.db")
    
    # Generate sample data
    print("📊 Generating sample data...")
    np.random.seed(42)
    
    for i in range(60):
        date = datetime.now() - timedelta(days=59-i)
        
        # Simulate consciousness readings with patterns
        base_level = 7.0
        time_effect = np.sin(i / 10) * 2
        meditation_effect = np.random.choice([0, 1, 2]) * 0.5
        noise = np.random.randn() * 0.5
        
        reading = {
            'timestamp': date.isoformat(),
            'consciousness_level': base_level + time_effect + meditation_effect + noise,
            'meditation_duration': np.random.choice([0, 15, 30, 45, 60]),
            'sleep_quality': np.random.uniform(5, 10),
            'stress_level': np.random.uniform(1, 8),
            'energy_level': np.random.uniform(4, 10),
            'focus_score': np.random.uniform(5, 10),
            'emotional_state': np.random.choice(['calm', 'energized', 'tired', 'stressed']),
            'notes': f'Day {i+1} reading'
        }
        
        engine.add_reading(reading)
    
    print(f"✅ Added 60 sample readings\n")
    
    # Train ML models
    print("🤖 Training ML models...")
    engine.train_models()
    print()
    
    # Make a prediction
    print("🔮 Making prediction...")
    prediction = engine.predict_consciousness({
        'meditation_duration': 30,
        'sleep_quality': 8.5,
        'stress_level': 3.0,
        'energy_level': 8.0,
        'focus_score': 7.5
    })
    print(f"   Predicted consciousness level: {prediction['predicted_level']:.2f}")
    print(f"   Confidence: {prediction['confidence']:.2%}")
    print()
    
    # Detect patterns
    print("🔍 Detecting patterns...")
    patterns = engine.detect_patterns()
    for pattern in patterns:
        print(f"   ✓ {pattern['name']}: {pattern['description']}")
    print()
    
    # Detect anomalies
    print("⚠️  Detecting anomalies...")
    anomalies = engine.detect_anomalies()
    print(f"   Found {len(anomalies)} anomalies")
    print()
    
    # Generate insights
    print("💡 Generating insights...")
    insights = engine.generate_insights()
    for insight in insights[:3]:
        print(f"   {insight['severity'].upper()}: {insight['title']}")
        print(f"   → {insight['description']}")
    print()
    
    # Generate comprehensive report
    print("📋 Generating comprehensive report...")
    report = engine.get_comprehensive_report()
    print(f"   Total readings: {report['total_readings']}")
    print(f"   Mean consciousness: {report['statistics']['mean']:.2f}")
    print(f"   Detected {len(report['patterns'])} patterns")
    print(f"   Generated {len(report['insights'])} insights")
    print()
    
    print("=" * 60)
    print("✅ Demo complete! Database saved to: demo_phoenix.db")
    print("=" * 60)
    
    engine.close()
