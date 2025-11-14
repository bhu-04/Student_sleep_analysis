# Student Sleep Dashboard

## Overview
The Student Sleep Dashboard is a Streamlit application designed to visualize and analyze student sleep patterns and their impact on academic performance. The application provides various tools for exploratory data analysis (EDA) and allows users to interactively explore the dataset.

## Project Structure
```
student-sleep-dashboard
├── app.py                     # Main entry point for the Streamlit application
├── requirements.txt           # Project dependencies
├── .gitignore                 # Files and directories to ignore by Git
├── data                       # Directory containing the dataset
│   └── student_sleep_patterns.csv  # Dataset with student sleep patterns and performance factors
├── src                        # Source code for data loading, EDA, and visualization
│   ├── __init__.py           # Marks the src directory as a Python package
│   ├── data_loader.py        # Functions for loading and preprocessing the dataset
│   ├── eda.py                # Functions for exploratory data analysis
│   ├── viz.py                # Functions for creating visualizations
│   └── utils.py              # Utility functions for data transformation and calculations
├── notebooks                  # Jupyter notebooks for interactive analysis
│   └── exploratory.ipynb      # Notebook for exploratory data analysis
├── tests                      # Unit tests for the project
│   └── test_data_loader.py    # Tests for data loading functions
└── README.md                  # Project documentation
```

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   cd student-sleep-dashboard
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Place the `student_sleep_patterns.csv` file in the `data` directory.

4. Run the Streamlit application:
   ```
   streamlit run app.py
   ```

## Features
- Interactive visualizations of student sleep patterns and performance factors.
- Exploratory data analysis tools to understand relationships between sleep, study hours, and academic performance.
- Filters to analyze specific subgroups based on gender, university year, and department.

## Usage
Use the sidebar controls to filter the data and explore various visualizations and statistics related to student sleep patterns. The application provides insights into average sleep duration, study hours, screen time, and more.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License
This project is licensed under the MIT License.