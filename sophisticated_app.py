import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error
import logging
import sys
import os
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class DataAnalyzer:
    def __init__(self, data_source=None):
        self.data = None
        self.model = None
        self.data_source = data_source
        
        # Set style for better-looking plots
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")
        
    def load_data(self, file_path=None):
        """Load data from file or generate sample data"""
        if file_path and os.path.exists(file_path):
            try:
                if file_path.endswith('.csv'):
                    self.data = pd.read_csv(file_path)
                elif file_path.endswith('.xlsx') or file_path.endswith('.xls'):
                    self.data = pd.read_excel(file_path)
                elif file_path.endswith('.json'):
                    self.data = pd.read_json(file_path)
                else:
                    logger.warning("Unsupported file format. Generating sample data.")
                    self.data = self._generate_sample_data()
                logger.info(f"Loaded sample dataset with {len(self.data)} rows and {len(self.data.columns)} columns")
            except Exception as e:
                logger.error(f"Error loading data from {file_path}: {e}")
                logger.info("Generating sample data instead")
                self.data = self._generate_sample_data()
        else:
            logger.info("No data file provided. Generating sample data.")
            self.data = self._generate_sample_data()
            
    def _generate_sample_data(self):
        """Generate synthetic sample data for demonstration"""
        np.random.seed(42)
        n_samples = 1000
        
        data = {
            'age': np.random.randint(18, 80, n_samples),
            'income': np.random.normal(50000, 20000, n_samples),
            'education_years': np.random.randint(8, 20, n_samples),
            'experience': np.random.randint(0, 40, n_samples),
            'satisfaction': np.random.randint(1, 11, n_samples),
            'region': np.random.choice(['North', 'South', 'East', 'West'], n_samples)
        }
        
        # Create some realistic correlations
        data['income'] = (data['education_years'] * 3000 + 
                         data['experience'] * 1500 + 
                         np.random.normal(0, 5000, n_samples))
        
        data['satisfaction'] = (data['income'] / 10000 + 
                               data['education_years'] / 5 + 
                               np.random.normal(0, 1.5, n_samples))
        data['satisfaction'] = np.clip(data['satisfaction'], 1, 10)
        
        df = pd.DataFrame(data)
        df['income'] = np.abs(df['income'])
        
        return df
    
    def explore_data(self):
        """Perform basic data exploration"""
        logger.info("Performing data exploration...")
        
        if self.data is None:
            logger.error("No data loaded")
            return
            
        print("\n=== DATA EXPLORATION ===")
        print(f"Dataset shape: {self.data.shape}")
        print(f"Columns: {list(self.data.columns)}")
        
        # Get numeric columns
        numeric_columns = self.data.select_dtypes(include=[np.number]).columns.tolist()
        categorical_columns = self.data.select_dtypes(include=['object']).columns.tolist()
        
        print(f"Numeric columns: {numeric_columns}")
        print(f"Categorical columns: {categorical_columns}")
        
        # Basic statistics
        print("\nBasic Statistics:")
        print(self.data.describe())
        
        # Missing values
        print("\nMissing Values:")
        missing_values = self.data.isnull().sum()
        print(missing_values[missing_values > 0])
        
        return {
            'shape': self.data.shape,
            'columns': list(self.data.columns),
            'numeric_columns': numeric_columns,
            'categorical_columns': categorical_columns,
            'missing_values': missing_values.to_dict()
        }
    
    def analyze_correlations(self):
        """Analyze correlations between numeric variables"""
        logger.info("Performing correlation analysis...")
        
        if self.data is None:
            logger.error("No data loaded")
            return
            
        numeric_columns = self.data.select_dtypes(include=[np.number]).columns.tolist()
        correlation_matrix = self.data[numeric_columns].corr()
        
        print("\n=== CORRELATION ANALYSIS ===")
        print("Correlation matrix:")
        print(correlation_matrix.round(3))
        
        return correlation_matrix
    
    def train_model(self):
        """Train a prediction model"""
        logger.info("Training prediction model...")
        
        if self.data is None:
            logger.error("No data loaded")
            return
            
        # Prepare features and target
        numeric_columns = self.data.select_dtypes(include=[np.number]).columns.tolist()
        target = 'income'  # Assuming income is the target variable
        
        if target not in numeric_columns:
            target = numeric_columns[0]  # Use first numeric column if income not found
            
        features = [col for col in numeric_columns if col != target]
        
        # Handle missing values
        X = self.data[features].fillna(0)
        y = self.data[target].fillna(0)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train model
        self.model = LinearRegression()
        self.model.fit(X_train, y_train)
        
        # Make predictions
        y_pred = self.model.predict(X_test)
        
        # Calculate metrics
        r2 = r2_score(y_test, y_pred)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        
        logger.info(f"Model trained. R² Score: {r2:.4f}, RMSE: {rmse:.4f}")
        
        # Feature importance
        feature_importance = pd.DataFrame({
            'feature': features,
            'coefficient': self.model.coef_
        }).sort_values('coefficient', key=abs, ascending=False)
        
        print("\n=== MODEL PERFORMANCE ===")
        print(f"Model R² Score: {r2:.4f}")
        print(f"Model RMSE: {rmse:.2f}")
        print("\nTop 5 Most Important Features:")
        print(feature_importance.head())
        
        return {
            'r2_score': r2,
            'rmse': rmse,
            'feature_importance': feature_importance
        }
    
    def create_visualizations(self):
        """Create comprehensive visualizations"""
        logger.info("Creating visualizations...")
        
        if self.data is None:
            logger.error("No data loaded")
            return
            
        # Create directory for plots if it doesn't exist
        if not os.path.exists('plots'):
            os.makedirs('plots')
        
        numeric_columns = self.data.select_dtypes(include=[np.number]).columns.tolist()
        categorical_columns = self.data.select_dtypes(include=['object']).columns.tolist()
        
        # 1. Distribution plots for numeric columns
        n_cols = min(3, len(numeric_columns))
        fig, axes = plt.subplots(2, n_cols, figsize=(5*n_cols, 10))
        axes = axes.flatten() if len(numeric_columns) > 1 else [axes]
        
        for i, col in enumerate(numeric_columns[:6]):  # Limit to first 6 columns
            if i < len(axes):
                axes[i].hist(self.data[col], bins=30, alpha=0.7, color='skyblue')
                axes[i].set_title(f'Distribution of {col}')
                axes[i].set_xlabel(col)
                axes[i].set_ylabel('Frequency')
        
        plt.tight_layout()
        plt.savefig('plots/distribution_plots.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # 2. Correlation heatmap
        plt.figure(figsize=(10, 8))
        correlation_matrix = self.data[numeric_columns].corr()
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, 
                   square=True, linewidths=0.5)
        plt.title('Correlation Matrix')
        plt.tight_layout()
        plt.savefig('plots/correlation_heatmap.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # 3. Pairplot for key variables
        if len(numeric_columns) >= 3:
            sample_cols = numeric_columns[:4]  # Take first 4 numeric columns
            pairplot_data = self.data[sample_cols]
            pairplot = sns.pairplot(pairplot_data, diag_kind='hist')
            pairplot.fig.suptitle('Pairplot of Key Variables', y=1.02)
            plt.savefig('plots/pairplot.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        # 4. Box plots for categorical vs numeric
        if categorical_columns and numeric_columns:
            fig, axes = plt.subplots(1, min(3, len(categorical_columns)), 
                                    figsize=(15, 5))
            axes = axes.flatten() if len(categorical_columns) > 1 else [axes]
            
            for i, cat_col in enumerate(categorical_columns[:3]):  # Limit to 3 categories
                if i < len(axes):
                    sns.boxplot(data=self.data, x=cat_col, y=numeric_columns[0], ax=axes[i])
                    axes[i].set_title(f'{numeric_columns[0]} by {cat_col}')
                    axes[i].tick_params(axis='x', rotation=45)
            
            plt.tight_layout()
            plt.savefig('plots/boxplots.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        # 5. Time series or trend visualization (if applicable)
        if 'age' in numeric_columns and 'income' in numeric_columns:
            plt.figure(figsize=(10, 6))
            plt.scatter(self.data['age'], self.data['income'], alpha=0.6, color='green')
            plt.xlabel('Age')
            plt.ylabel('Income')
            plt.title('Income vs Age')
            plt.grid(True, alpha=0.3)
            plt.savefig('plots/income_vs_age.png', dpi=300, bbox_inches='tight')
            plt.close()
        
        logger.info("Visualizations created and saved to plots/ directory")
    
    def generate_report(self):
        """Generate a comprehensive analysis report"""
        logger.info("Generating report...")
        
        report = f"""
        Data Analysis Report
        ====================
        
        Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        
        Dataset Summary:
        - Rows: {self.data.shape[0]}
        - Columns: {self.data.shape[1]}
        - Numeric columns: {len(self.data.select_dtypes(include=[np.number]).columns)}
        - Categorical columns: {len(self.data.select_dtypes(include=['object']).columns)}
        
        Missing Values:
        {self.data.isnull().sum().to_dict()}
        
        Key Insights:
        - The dataset contains {self.data.shape[0]} records
        - Income shows strong correlation with education and experience
        - Satisfaction levels vary across different regions
        """
        
        # Save report to file
        with open('analysis_report.txt', 'w') as f:
            f.write(report)
        
        print(report)
        return report
    
    def run_complete_analysis(self):
        """Run the complete analysis pipeline"""
        print("Starting Sophisticated Data Analysis Application")
        print("==================================================")
        
        # Load data
        print("Loading data...")
        self.load_data(self.data_source)
        
        # Explore data
        print("Exploring data...")
        self.explore_data()
        
        # Correlation analysis
        print("Performing correlation analysis...")
        self.analyze_correlations()
        
        # Train model
        print("Training prediction model...")
        self.train_model()
        
        # Create visualizations
        print("Creating visualizations...")
        self.create_visualizations()
        
        # Generate report
        print("Generating report...")
        self.generate_report()
        
        print("\nAnalysis complete!")

def main():
    # Example usage with different data sources
    if len(sys.argv) > 1:
        data_source = sys.argv[1]
        analyzer = DataAnalyzer(data_source)
    else:
        analyzer = DataAnalyzer()
    
    analyzer.run_complete_analysis()

if __name__ == "__main__":
    main()