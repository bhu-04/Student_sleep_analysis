# Student Sleep Dashboard 📊💤

A comprehensive Streamlit application for visualizing and analyzing student sleep patterns and their impact on academic performance. This interactive dashboard provides exploratory data analysis tools to uncover insights about sleep quality, study habits, and lifestyle factors affecting student performance.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Features

- **Interactive Visualizations**: Dynamic charts and graphs showing sleep patterns, study hours, and academic performance
- **Correlation Analysis**: Heatmaps revealing relationships between lifestyle factors and academic outcomes
- **Multi-Factor Comparison**: Compare multiple variables side-by-side to identify patterns
- **Actionable Insights**: Data-driven recommendations based on analysis
- **Flexible Filtering**: Filter data by gender, university year, department, and other demographics
- **Statistical Analysis**: Comprehensive statistics and distribution visualizations

## 🗂️ Project Structure

```
student-sleep-dashboard/
├── app.py                              # Main Streamlit application entry point
├── requirements.txt                    # Python dependencies
├── .gitignore                          # Git ignore configuration
├── README.md                           # Project documentation
│
├── data/                               # Dataset storage
│   └── student_sleep_patterns.csv      # Student sleep and performance data
│
├── src/                                # Source code modules
│   ├── __init__.py                     # Package initializer
│   ├── data_loader.py                  # Data loading and preprocessing
│   ├── eda.py                          # Exploratory data analysis functions
│   ├── viz.py                          # Visualization creation functions
│   └── utils.py                        # Helper utilities
│
├── notebooks/                          # Jupyter notebooks
│   └── exploratory.ipynb               # Interactive EDA notebook
│
└── tests/                              # Unit tests
    └── test_data_loader.py             # Data loader tests
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager
- Git (for cloning the repository)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/student-sleep-dashboard.git
   cd student-sleep-dashboard
   ```

2. **Download the dataset**
   
   Download the dataset from [this Dropbox link](https://www.dropbox.com/scl/fo/o9gg6x7sau69rze5zlnrx/AOoaXEEmsHieYvk-QqQlwoU?rlkey=h600cs8o5uy3wwnqnkgz5wton&dl=0) and place the `student_sleep_patterns.csv` file in the `data/` directory.

3. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

6. **Open your browser**
   
   The app will automatically open at `http://localhost:8501`

## 📊 Dataset

The dashboard analyzes data from `student_sleep_patterns.csv`, which includes:

- **Demographics**: Student ID, Age, Gender, University Year
- **Sleep Metrics**: Sleep Duration, Sleep Quality
- **Academic Info**: GPA, Study Hours per Day
- **Lifestyle Factors**: Screen Time, Caffeine Intake, Physical Activity
- **Health Indicators**: Stress Level, Mental Health Status

## 🎯 Usage

### Dashboard Navigation

1. **Sidebar Controls**: Use filters to analyze specific student subgroups
   - Filter by gender, university year, department
   - Select date ranges and other parameters

2. **Main Dashboard**: Explore various sections:
   - **Overview Statistics**: Key metrics and summary statistics
   - **Correlation Heatmap**: Relationships between variables
   - **Multi-Factor Comparison**: Side-by-side variable analysis
   - **Insights**: Data-driven recommendations

3. **Interactive Features**: 
   - Hover over charts for detailed information
   - Download filtered data
   - Export visualizations

### Example Analyses

- Compare sleep duration vs GPA across different university years
- Identify correlations between screen time and sleep quality
- Analyze the impact of physical activity on stress levels
- Examine study hour patterns and their effect on academic performance

## 🔧 Development

### Running Tests

```bash
pytest tests/
```

### Code Structure

- `data_loader.py`: Handles CSV loading and data validation
- `eda.py`: Contains statistical analysis functions
- `viz.py`: Creates Plotly/Matplotlib visualizations
- `utils.py`: Helper functions for data transformations

### Adding New Features

1. Create new visualization functions in `src/viz.py`
2. Add analysis logic to `src/eda.py`
3. Update `app.py` to integrate new features
4. Write tests in `tests/`

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please ensure your code follows the existing style and includes appropriate tests.

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Dataset contributors and researchers in sleep science
- Streamlit community for excellent documentation
- All contributors who help improve this project

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.

---

**Made with ❤️ for better understanding of student sleep patterns**
