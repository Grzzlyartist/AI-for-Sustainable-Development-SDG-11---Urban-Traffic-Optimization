# AI for Sustainable Development: SDG 11 - Urban Traffic Optimization

An AI-powered machine learning system for optimizing urban traffic flow and public transport routes, addressing **SDG 11: Sustainable Cities and Communities**. This project combines data analysis of the Sustainable Development Report 2025 (SDR 2025) with machine learning techniques to provide insights and recommendations for sustainable urban planning.

## 🎯 Project Overview

This project consists of two main components:

1. **Traffic Optimization System** (`traffic_optimization.py`): A machine learning system that uses K-means clustering and linear regression to analyze urban traffic patterns and generate optimization recommendations.

2. **SDR 2025 Data Analysis** (`traffic_analysis.ipynb`): A Jupyter notebook for analyzing the Sustainable Development Report 2025 dataset, exploring urban sustainability metrics and indicators.

## ✨ Features

### Traffic Optimization System
- **Urban Zone Clustering**: Identifies distinct traffic patterns using K-means clustering
- **Traffic Metrics Prediction**: Predicts average speed, congestion levels, and CO2 emissions using linear regression
- **Optimization Recommendations**: Generates actionable recommendations for:
  - Reducing congestion through dedicated bus lanes and traffic signal optimization
  - Improving public transport accessibility
  - Reducing CO2 emissions through sustainable transportation initiatives
- **Comprehensive Visualizations**: Creates detailed charts and graphs for analysis

### Data Analysis
- Loads and analyzes SDR 2025 dataset from Excel files
- Explores multiple sheets: Overview, Codebook, and Full Data
- Provides dataset overview and descriptive statistics
- Interactive data exploration with visualizations

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository** (or download the project files):
   ```bash
   git clone <repository-url>
   cd "AI project 2"
   ```

2. **Install required dependencies**:
   ```bash
   pip install pandas numpy matplotlib seaborn scikit-learn plotly openpyxl
   ```

   Or install from requirements.txt (if available):
   ```bash
   pip install -r requirements.txt
   ```

### Required Packages

- `pandas` - Data manipulation and analysis
- `numpy` - Numerical computing
- `matplotlib` - Static plotting
- `seaborn` - Statistical data visualization
- `scikit-learn` - Machine learning algorithms
- `plotly` - Interactive visualizations
- `openpyxl` - Excel file reading/writing support

## 📖 Usage

### Running the Traffic Optimization System

Execute the main script to run the complete analysis:

```bash
python traffic_optimization.py
```

This will:
- Generate synthetic urban traffic data
- Perform clustering analysis to identify urban zones
- Train prediction models for traffic metrics
- Generate optimization recommendations
- Create visualizations saved to the `Assets/` folder

### Running the Data Analysis Notebook

1. **Start Jupyter Notebook**:
   ```bash
   jupyter notebook
   ```

2. **Open and run `traffic_analysis.ipynb`**:
   - Make sure the `SDR2025-data.xlsx` file is in the `Data/` directory
   - Run cells sequentially from top to bottom
   - The notebook will load and analyze the SDR 2025 dataset

### Expected Data Structure

```
AI project 2/
├── Data/
│   └── SDR2025-data.xlsx          # SDR 2025 dataset with sheets: Overview, Codebook, SDR2025 Data
├── Assets/
│   ├── clustering_results.png     # Generated visualizations
│   └── demo_screenshot.png
├── traffic_optimization.py        # Main ML optimization system
├── traffic_analysis.ipynb         # Data analysis notebook
└── README.md                      # This file
```

## 🔬 Methodology

### Machine Learning Approach

1. **Data Preprocessing**: 
   - Feature scaling using StandardScaler
   - Feature selection: hour_of_day, day_of_week, population_density, public_transport_stops, traffic_volume

2. **Clustering**:
   - K-means clustering (default: 4 clusters) to identify distinct urban traffic patterns
   - Cluster analysis reveals characteristics of different urban zones

3. **Regression Modeling**:
   - Linear regression for predicting:
     - Average speed
     - Congestion level
     - CO2 emissions

4. **Optimization Recommendations**:
   - Based on cluster characteristics, provides targeted recommendations for:
     - High congestion areas
     - Low transport access zones
     - High emission zones

## 📊 Outputs

The system generates several outputs:

- **Cluster Analysis**: Statistical summary of each identified urban zone
- **Model Performance Metrics**: MAE (Mean Absolute Error) and R² scores for predictions
- **Optimization Recommendations**: Actionable insights for each cluster
- **Visualizations**: 
  - Urban zones clustering by traffic patterns
  - Congestion vs Public Transport accessibility
  - Prediction accuracy plots
  - CO2 emissions distribution by cluster

## 🌱 Sustainability Impact

This project addresses **SDG 11: Sustainable Cities and Communities** by:

- **Reducing Traffic Congestion**: Identifying bottlenecks and recommending solutions
- **Lowering CO2 Emissions**: Providing data-driven insights for emission reduction
- **Improving Public Transport**: Optimizing routes and accessibility
- **Enabling Data-Driven Planning**: Supporting evidence-based urban development decisions

## 🛠️ Troubleshooting

### Common Issues

1. **`pd is not defined` error in notebook**:
   - Make sure to run cell 0 (imports) before running cell 1
   - Or the notebook will automatically import pandas if needed

2. **`Missing optional dependency 'openpyxl'`**:
   ```bash
   pip install openpyxl
   ```

3. **File not found errors**:
   - Ensure `SDR2025-data.xlsx` is in the `Data/` directory
   - Check that file paths are correct

4. **Import errors**:
   - Install all required packages using: `pip install pandas numpy matplotlib seaborn scikit-learn plotly openpyxl`

## 📝 Notes

- The traffic optimization system uses synthetic data generation for demonstration purposes
- For production use, replace with real-world traffic data
- The SDR 2025 dataset should be obtained from official sources
- Ensure all Excel sheets are properly formatted before analysis

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📄 License

This project is open source and available for educational and research purposes.

## 🙏 Acknowledgments

- Sustainable Development Report 2025 (SDR 2025) dataset
- United Nations Sustainable Development Goals (SDG 11)
- scikit-learn, pandas, and the open-source Python community

---

**Made with ❤️ for sustainable urban development**

