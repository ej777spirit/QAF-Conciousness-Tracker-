# 🔥 Phoenix ML Analytics Engine

**ML-Powered Consciousness Tracking with Database & Analytics**

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-required-orange.svg)](https://scikit-learn.org/)

A sophisticated machine learning analytics system for tracking and analyzing consciousness states, featuring predictive modeling, pattern detection, anomaly identification, and actionable insights.

---

## ✨ Features

### 🤖 Machine Learning
- **Predictive Modeling**: Random Forest classification + Gradient Boosting regression
- **Consciousness Forecasting**: Predict future consciousness levels with confidence scores
- **Automatic Feature Scaling**: Built-in StandardScaler for optimal performance
- **Model Persistence**: Train once, predict many times

### 📊 Advanced Analytics
- **Pattern Detection**: Identify temporal, correlation, and trend patterns
- **Anomaly Detection**: Statistical outlier identification using z-scores
- **Correlation Analysis**: Multi-dimensional factor correlation computation
- **Comprehensive Reporting**: All-in-one analytics dashboard

### 💡 Intelligent Insights
- **Actionable Recommendations**: AI-generated insights with severity classification
- **Trend Analysis**: Detect upward/downward consciousness trends
- **Factor Impact Assessment**: Understand what affects your consciousness
- **Consistency Monitoring**: Track variability and stability

### 💾 Robust Storage
- **SQLite Database**: Persistent, reliable data storage
- **4 Optimized Tables**: Readings, predictions, patterns, and insights
- **Query Performance**: Indexed timestamps for fast retrieval
- **Data Integrity**: Transaction-safe operations

### 📤 Export Capabilities
- **Multiple Formats**: CSV, JSON, and Excel export
- **Full History**: Export up to 365 days of data
- **Integration Ready**: Easy data sharing with other tools

---

## 🚀 Quick Start

### Installation

```bash
# Required dependencies
pip install numpy pandas scikit-learn

# Optional: For Excel export
pip install openpyxl
```

### Basic Usage

```python
from phoenix_ml_analytics import PhoenixMLAnalytics
from datetime import datetime

# Initialize engine
engine = PhoenixMLAnalytics("my_consciousness.db")

# Add a consciousness reading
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

# Get comprehensive analytics
report = engine.get_comprehensive_report()
print(f"Mean consciousness: {report['statistics']['mean']:.2f}")
print(f"Patterns detected: {len(report['patterns'])}")
print(f"Insights generated: {len(report['insights'])}")

# Close connection
engine.close()
```

---

## 📖 Core Concepts

### Consciousness Reading
A complete snapshot of your consciousness state:

```python
{
    'consciousness_level': 8.5,     # Primary metric (0-10 scale)
    'meditation_duration': 30,      # Minutes of practice
    'sleep_quality': 8.0,           # Sleep rating (0-10)
    'stress_level': 3.0,            # Stress level (0-10)
    'energy_level': 7.5,            # Energy level (0-10)
    'focus_score': 8.0,             # Focus ability (0-10)
    'emotional_state': 'calm',      # Descriptive state
    'notes': 'Morning session'      # Additional context
}
```

### Machine Learning Workflow

1. **Collect Data**: Add 50+ readings over time
2. **Train Models**: Run `train_models()` to build predictive models
3. **Make Predictions**: Forecast future consciousness levels
4. **Track Accuracy**: Models improve with more data

```python
# Train models (requires 50+ readings)
engine.train_models()

# Make prediction
prediction = engine.predict_consciousness({
    'meditation_duration': 45,
    'sleep_quality': 9.0,
    'stress_level': 2.0,
    'energy_level': 8.5,
    'focus_score': 8.0
})

print(f"Predicted level: {prediction['predicted_level']:.2f}")
print(f"Confidence: {prediction['confidence']:.2%}")
```

---

## 🎯 Use Cases

### 1. Personal Consciousness Tracking
Track your daily consciousness levels and understand what factors influence them.

```python
# Daily morning routine
morning = {
    'consciousness_level': 7.5,
    'meditation_duration': 20,
    'sleep_quality': 8.0,
    'energy_level': 7.0
}
engine.add_reading(morning)

# Get daily insights
insights = engine.generate_insights()
for insight in insights:
    if insight['actionable']:
        print(f"📌 {insight['title']}: {insight['description']}")
```

### 2. Meditation Practice Optimization
Analyze the impact of meditation on consciousness levels.

```python
# Get correlations
correlations = engine.calculate_correlations()
med_impact = correlations.get('meditation_duration', 0)

if med_impact > 0.5:
    print(f"✅ Meditation strongly increases consciousness ({med_impact:.2f})")
else:
    print(f"🤔 Meditation shows weak correlation ({med_impact:.2f})")
```

### 3. Pattern Recognition
Discover your consciousness patterns automatically.

```python
patterns = engine.detect_patterns()
for pattern in patterns:
    print(f"🔍 {pattern['name']}")
    print(f"   {pattern['description']}")
    print(f"   Confidence: {pattern['confidence']:.2%}")
```

### 4. Anomaly Detection
Identify unusual readings that need attention.

```python
anomalies = engine.detect_anomalies(threshold=2.0)
if anomalies:
    print(f"⚠️ {len(anomalies)} unusual readings detected!")
    for anomaly in anomalies:
        print(f"   {anomaly['timestamp']}: {anomaly['description']}")
```

---

## 📊 Analytics Dashboard

### Statistics
```python
report = engine.get_comprehensive_report()
stats = report['statistics']

print(f"""
📈 Statistics (30 days):
   Mean:   {stats['mean']:.2f}
   Median: {stats['median']:.2f}
   Std Dev: {stats['std_dev']:.2f}
   Range:  {stats['min']:.2f} - {stats['max']:.2f}
""")
```

### Patterns
```python
for pattern in report['patterns']:
    print(f"✓ {pattern['type'].upper()}: {pattern['name']}")
    print(f"  {pattern['description']}")
```

### Insights
```python
for insight in report['insights']:
    emoji = {
        'success': '✅',
        'warning': '⚠️',
        'info': 'ℹ️'
    }.get(insight['severity'], '•')
    
    print(f"{emoji} {insight['title']}")
    if insight['actionable']:
        print(f"   ACTION: {insight['description']}")
```

---

## 🔬 Advanced Features

### Custom Analysis Periods
```python
# Last 7 days
week_data = engine.get_readings(days=7)

# Last 90 days
quarter_data = engine.get_readings(days=90)

# Specific period analysis
patterns = engine.detect_patterns(week_data)
anomalies = engine.detect_anomalies(week_data, threshold=2.5)
```

### Data Export
```python
# Export to CSV
engine.export_data('consciousness.csv', format='csv')

# Export to JSON
engine.export_data('consciousness.json', format='json')

# Export to Excel
engine.export_data('consciousness.xlsx', format='excel')
```

### Context Manager
```python
# Automatic resource cleanup
with PhoenixMLAnalytics("data.db") as engine:
    engine.add_reading(reading)
    report = engine.get_comprehensive_report()
# Connection automatically closed
```

---

## 🧪 Testing

Run the comprehensive test suite:

```bash
python test_ml_analytics.py
```

Test coverage includes:
- ✅ Database initialization and schema
- ✅ Reading CRUD operations
- ✅ ML model training and prediction
- ✅ Pattern detection algorithms
- ✅ Anomaly detection
- ✅ Correlation analysis
- ✅ Insight generation
- ✅ Data export (CSV, JSON, Excel)
- ✅ Edge cases and error handling
- ✅ Performance tests (1000+ readings)

---

## 📚 Documentation

- **[API Documentation](OPTION_E_DOCUMENTATION.md)**: Complete API reference
- **[Test Suite](test_ml_analytics.py)**: Comprehensive testing examples
- **[Database Schema](#database-schema)**: Table structures and relationships

---

## 🗄️ Database Schema

### Tables Overview

| Table | Purpose | Key Fields |
|-------|---------|------------|
| `consciousness_readings` | Primary data storage | timestamp, consciousness_level, all metrics |
| `ml_predictions` | ML prediction history | predicted_value, confidence, actual_value |
| `detected_patterns` | Pattern detection results | pattern_type, confidence, metadata |
| `analytics_insights` | Generated insights | type, severity, actionable |

### consciousness_readings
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
);
```

---

## 🛠️ Requirements

### Core Dependencies
- Python 3.7+
- numpy
- pandas
- scikit-learn

### Optional Dependencies
- openpyxl (for Excel export)

---

## 📈 Performance

- **Fast Insertions**: 1000+ readings/second
- **Quick Queries**: Indexed timestamp lookups
- **Efficient ML**: StandardScaler + optimized models
- **Low Memory**: SQLite on-disk storage

### Benchmarks
```
Operation                    Time
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Add 1000 readings           < 10s
Train models (100 samples)  < 5s
Generate report             < 1s
Detect patterns             < 0.5s
Export to CSV (1000 rows)   < 2s
```

---

## 🤝 Integration Examples

### With QAF Consciousness Tracker
```python
from phoenix_ml_analytics import PhoenixMLAnalytics
from qaf_consciousness_tracker import ConsciousnessTracker

# Initialize both systems
tracker = ConsciousnessTracker()
engine = PhoenixMLAnalytics("qaf_analytics.db")

# Track and analyze
reading = tracker.record_session()
engine.add_reading(reading)

# Get ML predictions
prediction = engine.predict_consciousness(reading)
tracker.update_forecast(prediction)
```

### With REST API
```python
from flask import Flask, jsonify
app = Flask(__name__)
engine = PhoenixMLAnalytics("api_data.db")

@app.route('/report')
def get_report():
    report = engine.get_comprehensive_report()
    return jsonify(report)

@app.route('/predict', methods=['POST'])
def predict():
    features = request.json
    prediction = engine.predict_consciousness(features)
    return jsonify(prediction)
```

---

## 🎓 Best Practices

### 1. Data Collection
✅ **DO**:
- Record daily at consistent times
- Fill in all optional fields
- Add meaningful notes
- Use accurate timestamps

❌ **DON'T**:
- Skip days frequently
- Use inconsistent scales
- Forget to record context

### 2. Model Training
✅ **DO**:
- Train with 50+ readings
- Retrain weekly
- Monitor accuracy metrics
- Keep historical data

❌ **DON'T**:
- Train with < 50 readings
- Never retrain models
- Delete old data

### 3. Analysis
✅ **DO**:
- Review insights daily
- Check patterns weekly
- Monitor anomalies
- Export data regularly

❌ **DON'T**:
- Ignore insights
- Skip pattern analysis
- Dismiss anomalies

---

## 🐛 Troubleshooting

### Issue: Models won't train
**Solution**: Ensure you have at least 50 readings
```python
df = engine.get_readings(days=365)
if len(df) < 50:
    print(f"Need {50 - len(df)} more readings")
```

### Issue: Low prediction confidence
**Solution**: Add more diverse training data
```python
# Vary your readings
- Different meditation durations
- Various stress levels
- Different times of day
```

### Issue: No patterns detected
**Solution**: Collect more consistent data
```python
# Record daily for 2+ weeks
# Maintain consistent measurement times
```

---

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Built with scikit-learn
- Powered by NumPy and pandas
- Database by SQLite

---

## 📞 Support

- **Issues**: [GitHub Issues]
- **Documentation**: [Full API Docs](OPTION_E_DOCUMENTATION.md)
- **Email**: [Your Email]

---

## 🗺️ Roadmap

### v1.1 (Planned)
- [ ] Multi-user support
- [ ] Web dashboard
- [ ] Mobile app integration
- [ ] Cloud sync

### v1.2 (Future)
- [ ] Deep learning models
- [ ] Real-time analytics
- [ ] Custom plugins
- [ ] API authentication

---

## 📊 Example Output

```
🔥 PHOENIX ML ANALYTICS ENGINE
════════════════════════════════════════════════════════════

📊 Generating sample data...
✅ Added 60 sample readings

🤖 Training ML models...
✅ Models trained successfully!
   Classification accuracy: 87.50%
   Regression RMSE: 0.456

🔮 Making prediction...
   Predicted consciousness level: 8.25
   Confidence: 92.3%

🔍 Detecting patterns...
   ✓ Daily Peak Pattern: Peak consciousness at 14:00, lowest at 4:00
   ✓ Meditation Impact: Meditation shows positive correlation (0.68)
   ✓ Recent Trend: Consciousness increasing by 1.2 points

💡 Generating insights...
   INFO: Strong Link: Meditation Duration
   → Your meditation duration shows strong positive correlation (0.68)
   SUCCESS: Excellent Consistency
   → Your consciousness levels are very consistent (σ=0.82)
   SUCCESS: 📈 Upward Trend
   → Your consciousness has increased by 1.2 points over the past week!

📋 Generating comprehensive report...
   Total readings: 60
   Mean consciousness: 7.85
   Detected 3 patterns
   Generated 3 insights

════════════════════════════════════════════════════════════
✅ Demo complete! Database saved to: demo_phoenix.db
════════════════════════════════════════════════════════════
```

---

**Built with ❤️ for the consciousness community**

*Transform your consciousness tracking with Phoenix ML Analytics* 🔥
