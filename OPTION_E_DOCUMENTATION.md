# Phoenix ML Analytics Engine - API Documentation

## Table of Contents
1. [Overview](#overview)
2. [Installation](#installation)
3. [Quick Start](#quick-start)
4. [Core Classes](#core-classes)
5. [API Reference](#api-reference)
6. [Database Schema](#database-schema)
7. [Examples](#examples)
8. [Best Practices](#best-practices)

---

## Overview

The Phoenix ML Analytics Engine is a sophisticated machine learning-powered analytics system for consciousness tracking. It provides:

- **ML-Powered Predictions**: Random Forest and Gradient Boosting models for consciousness level forecasting
- **Pattern Detection**: Automatic identification of temporal, correlation, and trend patterns
- **Anomaly Detection**: Statistical outlier detection using z-score analysis
- **Correlation Analysis**: Multi-dimensional factor correlation computation
- **Actionable Insights**: AI-generated insights with severity classification
- **Persistent Storage**: SQLite database for all data and analytics
- **Data Export**: CSV, JSON, and Excel export capabilities

---

## Installation

### Requirements
```bash
pip install numpy pandas scikit-learn
```

### Optional Dependencies
```bash
pip install openpyxl  # For Excel export
```

### Setup
```python
from phoenix_ml_analytics import PhoenixMLAnalytics

# Initialize engine
engine = PhoenixMLAnalytics("my_analytics.db")
```

---

## Quick Start

### Basic Usage

```python
from phoenix_ml_analytics import PhoenixMLAnalytics
from datetime import datetime

# Initialize
engine = PhoenixMLAnalytics("consciousness.db")

# Add a reading
reading = {
    'timestamp': datetime.now().isoformat(),
    'consciousness_level': 8.5,
    'meditation_duration': 30,
    'sleep_quality': 8.0,
    'stress_level': 3.0,
    'energy_level': 7.5,
    'focus_score': 8.0,
    'emotional_state': 'calm',
    'notes': 'Morning meditation session'
}
engine.add_reading(reading)

# Train ML models (requires 50+ readings)
engine.train_models()

# Make predictions
prediction = engine.predict_consciousness({
    'meditation_duration': 30,
    'sleep_quality': 8.0,
    'stress_level': 3.0,
    'energy_level': 7.5,
    'focus_score': 8.0
})

print(f"Predicted level: {prediction['predicted_level']:.2f}")
print(f"Confidence: {prediction['confidence']:.2%}")

# Generate comprehensive report
report = engine.get_comprehensive_report()

# Close when done
engine.close()
```

---

## Core Classes

### PhoenixMLAnalytics

Main analytics engine class.

**Constructor:**
```python
PhoenixMLAnalytics(db_path: str = "phoenix_analytics.db")
```

**Parameters:**
- `db_path` (str): Path to SQLite database file (default: "phoenix_analytics.db")

**Attributes:**
- `connection`: SQLite database connection
- `scaler`: StandardScaler for feature normalization
- `classifier_model`: Random Forest classifier
- `regression_model`: Gradient Boosting regressor
- `is_trained` (bool): Whether ML models are trained
- `cache` (dict): Analytics results cache

---

## API Reference

### Data Management

#### add_reading()
Add a consciousness reading to the database.

```python
def add_reading(data: Dict[str, Any]) -> int
```

**Parameters:**
- `data` (dict): Reading data dictionary

**Required Fields:**
- `consciousness_level` (float): Consciousness level (0-10 scale)

**Optional Fields:**
- `timestamp` (str): ISO format timestamp (default: current time)
- `meditation_duration` (int): Minutes of meditation (default: 0)
- `sleep_quality` (float): Sleep quality 0-10 (default: 0.0)
- `stress_level` (float): Stress level 0-10 (default: 0.0)
- `energy_level` (float): Energy level 0-10 (default: 0.0)
- `focus_score` (float): Focus score 0-10 (default: 0.0)
- `emotional_state` (str): Emotional state description (default: '')
- `notes` (str): Additional notes (default: '')

**Returns:**
- `int`: Reading ID

**Example:**
```python
reading_id = engine.add_reading({
    'consciousness_level': 8.5,
    'meditation_duration': 30,
    'sleep_quality': 8.0,
    'stress_level': 3.0,
    'energy_level': 7.5,
    'focus_score': 8.0,
    'emotional_state': 'calm',
    'notes': 'Morning session'
})
```

---

#### get_readings()
Retrieve consciousness readings from database.

```python
def get_readings(days: int = 30) -> pd.DataFrame
```

**Parameters:**
- `days` (int): Number of days to retrieve (default: 30)

**Returns:**
- `pd.DataFrame`: DataFrame with all readings and columns

**Example:**
```python
df = engine.get_readings(days=7)  # Last 7 days
print(f"Retrieved {len(df)} readings")
```

---

### Machine Learning

#### train_models()
Train ML models on historical data.

```python
def train_models(df: Optional[pd.DataFrame] = None)
```

**Parameters:**
- `df` (DataFrame, optional): Training data. If None, loads from database

**Requirements:**
- Minimum 50 readings for training
- scikit-learn must be installed

**Side Effects:**
- Sets `is_trained = True` on success
- Prints training metrics

**Example:**
```python
engine.train_models()
# Output:
# ✅ Models trained successfully!
#    Classification accuracy: 87.50%
#    Regression RMSE: 0.456
```

---

#### predict_consciousness()
Predict consciousness level based on input features.

```python
def predict_consciousness(features: Dict[str, float]) -> Dict[str, Any]
```

**Parameters:**
- `features` (dict): Feature values

**Required Features:**
- `meditation_duration` (float): Minutes of meditation
- `sleep_quality` (float): Sleep quality 0-10
- `stress_level` (float): Stress level 0-10
- `energy_level` (float): Energy level 0-10
- `focus_score` (float): Focus score 0-10

**Returns:**
Dictionary with:
- `predicted_level` (float): Predicted consciousness level
- `high_consciousness` (bool): Whether predicted as high consciousness state
- `confidence` (float): Prediction confidence 0-1
- `class_probabilities` (dict): Probabilities for low/high classes

**Example:**
```python
prediction = engine.predict_consciousness({
    'meditation_duration': 45,
    'sleep_quality': 9.0,
    'stress_level': 2.0,
    'energy_level': 8.5,
    'focus_score': 8.0
})

print(f"Predicted: {prediction['predicted_level']:.2f}")
print(f"High consciousness: {prediction['high_consciousness']}")
print(f"Confidence: {prediction['confidence']:.2%}")
```

---

### Pattern Detection

#### detect_patterns()
Detect patterns in consciousness data.

```python
def detect_patterns(df: Optional[pd.DataFrame] = None) -> List[Dict[str, Any]]
```

**Parameters:**
- `df` (DataFrame, optional): Data to analyze. If None, loads from database

**Returns:**
- `List[Dict]`: List of detected patterns

**Pattern Types:**
- `temporal`: Time-of-day patterns
- `correlation`: Factor correlation patterns
- `trend`: Trend patterns (increasing/decreasing)

**Pattern Dictionary Keys:**
- `type` (str): Pattern type
- `name` (str): Pattern name
- `description` (str): Human-readable description
- `confidence` (float): Detection confidence 0-1
- `metadata` (dict): Additional pattern data

**Example:**
```python
patterns = engine.detect_patterns()
for pattern in patterns:
    print(f"{pattern['name']}: {pattern['description']}")
    print(f"Confidence: {pattern['confidence']:.2%}")
```

---

#### detect_anomalies()
Detect anomalies in consciousness readings.

```python
def detect_anomalies(df: Optional[pd.DataFrame] = None, 
                    threshold: float = 2.0) -> List[Dict[str, Any]]
```

**Parameters:**
- `df` (DataFrame, optional): Data to analyze
- `threshold` (float): Z-score threshold for anomaly detection (default: 2.0)

**Returns:**
- `List[Dict]`: List of detected anomalies

**Anomaly Dictionary Keys:**
- `timestamp` (str): ISO format timestamp
- `consciousness_level` (float): Reading value
- `z_score` (float): Statistical z-score
- `type` (str): Anomaly type
- `severity` (str): 'high' or 'medium'
- `description` (str): Description

**Example:**
```python
anomalies = engine.detect_anomalies(threshold=2.5)
for anomaly in anomalies:
    print(f"Anomaly at {anomaly['timestamp']}")
    print(f"  Level: {anomaly['consciousness_level']:.2f}")
    print(f"  Z-score: {anomaly['z_score']:.2f}")
```

---

### Analytics

#### calculate_correlations()
Calculate correlations between factors and consciousness level.

```python
def calculate_correlations(df: Optional[pd.DataFrame] = None) -> Dict[str, float]
```

**Parameters:**
- `df` (DataFrame, optional): Data to analyze

**Returns:**
- `Dict[str, float]`: Correlation coefficients for each factor

**Factors Analyzed:**
- `meditation_duration`
- `sleep_quality`
- `stress_level`
- `energy_level`
- `focus_score`

**Example:**
```python
correlations = engine.calculate_correlations()
for factor, corr in correlations.items():
    direction = "positive" if corr > 0 else "negative"
    print(f"{factor}: {corr:.3f} ({direction})")
```

---

#### generate_insights()
Generate actionable insights from data.

```python
def generate_insights(df: Optional[pd.DataFrame] = None) -> List[Dict[str, Any]]
```

**Parameters:**
- `df` (DataFrame, optional): Data to analyze

**Returns:**
- `List[Dict]`: List of insights

**Insight Types:**
- `correlation`: Factor correlation insights
- `variability`: Consistency/variability insights
- `trend`: Trend insights

**Insight Dictionary Keys:**
- `type` (str): Insight type
- `title` (str): Insight title
- `description` (str): Detailed description
- `severity` (str): 'success', 'info', or 'warning'
- `actionable` (bool): Whether requires action
- `metadata` (dict): Additional data

**Example:**
```python
insights = engine.generate_insights()
for insight in insights:
    icon = "✅" if insight['severity'] == 'success' else "⚠️"
    print(f"{icon} {insight['title']}")
    print(f"   {insight['description']}")
```

---

#### get_comprehensive_report()
Generate complete analytics report.

```python
def get_comprehensive_report() -> Dict[str, Any]
```

**Returns:**
Dictionary containing:
- `period` (str): Analysis period
- `total_readings` (int): Total number of readings
- `date_range` (dict): Start and end timestamps
- `statistics` (dict): Statistical measures
- `patterns` (list): Detected patterns
- `anomalies` (list): Detected anomalies
- `correlations` (dict): Correlation coefficients
- `insights` (list): Generated insights
- `predictions` (dict, optional): Latest predictions if models trained

**Example:**
```python
report = engine.get_comprehensive_report()

print(f"Period: {report['period']}")
print(f"Readings: {report['total_readings']}")
print(f"Mean consciousness: {report['statistics']['mean']:.2f}")
print(f"Patterns found: {len(report['patterns'])}")
print(f"Insights generated: {len(report['insights'])}")
```

---

### Data Export

#### export_data()
Export data to file.

```python
def export_data(filepath: str, format: str = 'csv')
```

**Parameters:**
- `filepath` (str): Output file path
- `format` (str): Export format - 'csv', 'json', or 'excel'

**Exports:**
- Last 365 days of data
- All fields from consciousness_readings table

**Example:**
```python
# Export as CSV
engine.export_data('consciousness_data.csv', format='csv')

# Export as JSON
engine.export_data('consciousness_data.json', format='json')

# Export as Excel
engine.export_data('consciousness_data.xlsx', format='excel')
```

---

### Utility Methods

#### close()
Close database connection.

```python
def close()
```

**Example:**
```python
engine.close()
```

---

#### Context Manager Support
Use with context manager for automatic cleanup.

```python
with PhoenixMLAnalytics("data.db") as engine:
    engine.add_reading(reading_data)
    report = engine.get_comprehensive_report()
# Connection automatically closed
```

---

## Database Schema

### consciousness_readings
Primary table for consciousness readings.

```sql
CREATE TABLE consciousness_readings (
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
```

### ml_predictions
Stores ML model predictions.

```sql
CREATE TABLE ml_predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    prediction_type TEXT NOT NULL,
    predicted_value REAL,
    confidence REAL,
    actual_value REAL,
    accuracy REAL,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
)
```

### detected_patterns
Stores detected patterns.

```sql
CREATE TABLE detected_patterns (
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
```

### analytics_insights
Stores generated insights.

```sql
CREATE TABLE analytics_insights (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    insight_type TEXT NOT NULL,
    title TEXT,
    description TEXT,
    severity TEXT,
    actionable BOOLEAN,
    metadata TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
)
```

---

## Examples

### Example 1: Daily Tracking Workflow

```python
from phoenix_ml_analytics import PhoenixMLAnalytics
from datetime import datetime

engine = PhoenixMLAnalytics("daily_tracking.db")

# Morning reading
morning_reading = {
    'timestamp': datetime.now().isoformat(),
    'consciousness_level': 7.5,
    'meditation_duration': 20,
    'sleep_quality': 8.0,
    'stress_level': 3.0,
    'energy_level': 7.0,
    'focus_score': 7.5,
    'emotional_state': 'calm',
    'notes': 'Morning meditation after good sleep'
}
engine.add_reading(morning_reading)

# Check for insights
insights = engine.generate_insights()
for insight in insights:
    if insight['actionable']:
        print(f"Action needed: {insight['title']}")
        print(f"  {insight['description']}")

engine.close()
```

### Example 2: Weekly Analysis

```python
# Get last week's data
df = engine.get_readings(days=7)

# Detect patterns
patterns = engine.detect_patterns(df)
print(f"Found {len(patterns)} patterns this week")

# Check for anomalies
anomalies = engine.detect_anomalies(df)
if anomalies:
    print(f"⚠️ {len(anomalies)} unusual readings detected")

# Calculate correlations
correlations = engine.calculate_correlations(df)
strongest = max(correlations.items(), key=lambda x: abs(x[1]))
print(f"Strongest correlation: {strongest[0]} ({strongest[1]:.3f})")
```

### Example 3: ML-Powered Predictions

```python
# Train models on historical data
engine.train_models()

# Predict tomorrow's consciousness level
tomorrow_features = {
    'meditation_duration': 30,  # Plan to meditate 30 min
    'sleep_quality': 8.0,       # Expect good sleep
    'stress_level': 4.0,        # Moderate stress
    'energy_level': 7.5,        # Good energy
    'focus_score': 7.0          # Good focus
}

prediction = engine.predict_consciousness(tomorrow_features)
print(f"Predicted consciousness: {prediction['predicted_level']:.2f}")
print(f"Confidence: {prediction['confidence']:.2%}")

if prediction['high_consciousness']:
    print("✨ High consciousness state predicted!")
```

---

## Best Practices

### 1. Regular Data Collection
- Add readings daily for best results
- Include all optional fields when possible
- Be consistent with measurement timing

### 2. Model Training
- Retrain models weekly after collecting 50+ readings
- Retrain when patterns change significantly
- Keep at least 90 days of historical data

### 3. Data Quality
- Use consistent scales (0-10) for all metrics
- Record accurate timestamps
- Add meaningful notes for context

### 4. Analysis Frequency
- Run `get_comprehensive_report()` weekly
- Check `generate_insights()` daily
- Monitor `detect_anomalies()` for unusual readings

### 5. Database Management
- Use context managers for automatic cleanup
- Export data regularly for backup
- Close connections when done

### 6. Performance
- Use `days` parameter to limit data retrieval
- Cache results when running multiple analyses
- Close connections to free resources

---

## Error Handling

```python
from phoenix_ml_analytics import PhoenixMLAnalytics

try:
    engine = PhoenixMLAnalytics("data.db")
    
    # Add reading with validation
    if reading['consciousness_level'] < 0 or reading['consciousness_level'] > 10:
        raise ValueError("Consciousness level must be between 0 and 10")
    
    engine.add_reading(reading)
    
    # Train with error handling
    if len(engine.get_readings()) >= 50:
        engine.train_models()
    else:
        print("Need more data for training")
        
except Exception as e:
    print(f"Error: {e}")
finally:
    engine.close()
```

---

## Support & Contributing

For issues, questions, or contributions:
- GitHub: [Your Repository URL]
- Email: [Your Email]
- Documentation: [Documentation URL]

---

**Version:** 1.0.0  
**Last Updated:** 2024  
**License:** MIT
