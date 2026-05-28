# Sophisticated Data Analysis Application

A comprehensive data analysis and visualization tool that handles both synthetic and real data sources with advanced statistical analysis, machine learning, and visualization capabilities.

## Features

- **Data Import**: Load data from CSV, Excel, and JSON files
- **Data Exploration**: Comprehensive data inspection and summary statistics
- **Statistical Analysis**: Correlation analysis and descriptive statistics
- **Machine Learning**: Linear regression model training and evaluation
- **Data Visualization**: Multiple chart types including histograms, heatmaps, pairplots, and more
- **Report Generation**: Automated analysis reports with insights

## Requirements

- Python 3.7+
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- requests

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage
```bash
python sophisticated_app.py
```

### With Data File
```bash
python sophisticated_app.py data.csv
# or
python sophisticated_app.py data.xlsx
# or
python sophisticated_app.py data.json
```

## Example Data Files

The application can work with any tabular data. Here's an example of the expected structure for CSV files:

```csv
age,income,education_years,experience,satisfaction,region
25,50000,16,3,7,North
30,65000,18,8,8,South
...
```

## Output

The application generates:
1. **Data exploration results** with statistics and insights
2. **Correlation analysis** between variables
3. **Machine learning model** performance metrics
4. **Multiple visualizations** saved in the `plots/` directory:
   - Distribution plots for numeric variables
   - Correlation heatmap
   - Pairplot of key variables
   - Box plots comparing categories
   - Income vs Age scatter plot
5. **Comprehensive analysis report** saved as `analysis_report.txt`

## Example Output

```
Starting Sophisticated Data Analysis Application
==================================================

Loading data...
Loaded sample dataset with 1000 rows and 6 columns

Basic Statistics:
Dataset shape: (1000, 6)
Columns: ['age', 'income', 'education_years', 'experience', 'satisfaction', 'region']
Numeric columns: ['age', 'income', 'education_years', 'experience', 'satisfaction']
...

=== CORRELATION ANALYSIS ===
Correlation matrix:
                   age  income  education_years  experience  satisfaction
age              1.000   0.021            0.059      -0.011         0.039
income           0.021   1.000            0.533       0.842         0.491
education_years  0.059   0.533            1.000       0.057         0.417
experience      -0.011   0.842            0.057       1.000         0.330
satisfaction     0.039   0.491            0.417       0.330         1.000

=== MODEL PERFORMANCE ===
Model R² Score: 0.9440
Model RMSE: 5108.78
Top 5 Most Important Features:
           feature  coefficient
1  education_years  2902.972547
2       experience  1496.214224
3     satisfaction   521.297495
0              age     1.963929

Creating visualizations...
Visualizations created and saved to plots/ directory

Generating report...
        Data Analysis Report
        ====================
        
        Generated on: 2026-05-28 16:45:12
        
        Dataset Summary:
        - Rows: 1000
        - Columns: 6
        - Numeric columns: 5
        - Categorical columns: 1
        
        Missing Values:
        {
  "age": 0,
  "income": 0,
  "education_years": 0,
  "experience": 0,
  "satisfaction": 0,
  "region": 0
        }
        
        Correlation Analysis:
                              age    income  education_years  experience  satisfaction
age              1.000000  0.021157         0.058702   -0.010823      0.038563
income           0.021157  1.000000         0.533097    0.842453      0.491098
education_years  0.058702  0.533097         1.000000    0.056886      0.417238
experience      -0.010823  0.842453         0.056886    1.000000      0.329885
satisfaction     0.038563  0.491098         0.417238    0.329885      1.000000
        
        Key Insights:
        - The dataset contains 1000 records
        - Income shows strong correlation with education and experience
        - Satisfaction levels vary across different regions
     

Analysis complete!
```

## Visualization Examples

The application creates several types of visualizations:
1. **Distribution plots** showing the spread of numeric variables
2. **Correlation heatmaps** showing relationships between variables
3. **Pairplots** showing relationships between multiple variables
4. **Box plots** comparing numeric values across categories
5. **Scatter plots** showing trends and patterns

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License.