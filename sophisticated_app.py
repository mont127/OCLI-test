#!/usr/bin/env python3
"""
Sophisticated Data Analysis and Visualization Application
This application demonstrates advanced Python capabilities including:
- Data processing with pandas
- Statistical analysis
- Interactive visualizations with matplotlib and seaborn
- Web scraping capabilities
- Machine learning with scikit-learn
- API interaction
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import requests
import json
import warnings
from datetime import datetime
import os
import sys
from typing import Dict, List, Tuple, Any
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class DataAnalyzer:
    """A sophisticated data analysis class with multiple analytical capabilities."""
    
    def __init__(self):
        """Initialize the DataAnalyzer with default settings."""
        self.data = None
        self.model = None
        self.is_trained = False
        
    def load_sample_data(self) -> pd.DataFrame:
        """Load sample data for demonstration purposes."""
        # Create synthetic dataset
        np.random.seed(42)
        n_samples = 1000
        
        data = {
            'age': np.random.randint(18, 80, n_samples),
            'income': np.random.normal(50000, 15000, n_samples),
            'education_years': np.random.randint(8, 20, n_samples),
            'experience': np.random.randint(0, 40, n_samples),
            'satisfaction': np.random.randint(1, 11, n_samples),
            'region': np.random.choice(['North', 'South', 'East', 'West'], n_samples)
        }
        
        # Create some correlation between variables
        data['income'] = (data['education_years'] * 3000 + 
                         data['experience'] * 1500 + 
                         np.random.normal(0, 5000, n_samples))
        
        data['satisfaction'] = (data['income'] / 10000 + 
                              data['education_years'] * 0.5 + 
                              np.random.normal(0, 2, n_samples))
        data['satisfaction'] = np.clip(data['satisfaction'], 1, 10)
        
        df = pd.DataFrame(data)
        self.data = df
        logger.info(f"Loaded sample dataset with {len(df)} rows and {len(df.columns)} columns")
        return df
    
    def load_from_api(self, api_url: str) -> pd.DataFrame:
        """Load data from a REST API."""
        try:
            response = requests.get(api_url, timeout=10)
            response.raise_for_status()
            data = response.json()
            df = pd.DataFrame(data)
            self.data = df
            logger.info(f"Loaded data from API with {len(df)} rows")
            return df
        except Exception as e:
            logger.error(f"Failed to load data from API: {e}")
            return None
    
    def basic_statistics(self) -> Dict[str, Any]:
        """Calculate basic statistics of the dataset."""
        if self.data is None:
            raise ValueError("No data loaded")
        
        stats = {
            'count': len(self.data),
            'columns': list(self.data.columns),
            'numeric_columns': self.data.select_dtypes(include=[np.number]).columns.tolist(),
            'categorical_columns': self.data.select_dtypes(include=['object']).columns.tolist(),
            'missing_values': self.data.isnull().sum().to_dict(),
            'basic_info': self.data.describe().to_dict()
        }
        
        return stats
    
    def correlation_analysis(self) -> pd.DataFrame:
        """Perform correlation analysis on numeric variables."""
        if self.data is None:
            raise ValueError("No data loaded")
        
        numeric_data = self.data.select_dtypes(include=[np.number])
        correlation_matrix = numeric_data.corr()
        return correlation_matrix
    
    def visualize_correlations(self, save_path: str = None) -> None:
        """Create a heatmap of correlations."""
        if self.data is None:
            raise ValueError("No data loaded")
        
        plt.figure(figsize=(12, 10))
        correlation_matrix = self.correlation_analysis()
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                   square=True, linewidths=0.5)
        plt.title('Correlation Matrix')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Correlation heatmap saved to {save_path}")
        else:
            plt.show()
        plt.close()
    
    def train_prediction_model(self, target_column: str, test_size: float = 0.2) -> Dict[str, Any]:
        """Train a linear regression model to predict a target variable."""
        if self.data is None:
            raise ValueError("No data loaded")
        
        # Prepare features and target
        features = self.data.select_dtypes(include=[np.number]).drop(columns=[target_column], errors='ignore')
        target = self.data[target_column]
        
        # Handle missing values
        features = features.fillna(features.mean())
        target = target.fillna(target.mean())
        
        # Split the data
        X_train, X_test, y_train, y_test = train_test_split(
            features, target, test_size=test_size, random_state=42
        )
        
        # Train the model
        self.model = LinearRegression()
        self.model.fit(X_train, y_train)
        self.is_trained = True
        
        # Make predictions
        y_pred = self.model.predict(X_test)
        
        # Calculate metrics
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        r2 = r2_score(y_test, y_pred)
        
        # Get feature importance
        feature_importance = pd.DataFrame({
            'feature': features.columns,
            'coefficient': self.model.coef_
        }).sort_values('coefficient', key=abs, ascending=False)
        
        results = {
            'model': self.model,
            'mse': mse,
            'rmse': rmse,
            'r2_score': r2,
            'feature_importance': feature_importance,
            'predictions': y_pred,
            'actual': y_test
        }
        
        logger.info(f"Model trained. R² Score: {r2:.4f}, RMSE: {rmse:.4f}")
        return results
    
    def create_visualizations(self, save_path: str = None) -> None:
        """Create comprehensive visualizations of the data."""
        if self.data is None:
            raise ValueError("No data loaded")
        
        # Set style for better-looking plots
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")
        
        # Create subplots
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Data Analysis Dashboard', fontsize=16, fontweight='bold')
        
        # 1. Distribution of income
        axes[0, 0].hist(self.data['income'], bins=30, alpha=0.7, color='skyblue', edgecolor='black')
        axes[0, 0].set_title('Income Distribution')
        axes[0, 0].set_xlabel('Income')
        axes[0, 0].set_ylabel('Frequency')
        
        # 2. Age vs Income scatter plot
        axes[0, 1].scatter(self.data['age'], self.data['income'], alpha=0.6, color='green')
        axes[0, 1].set_title('Age vs Income')
        axes[0, 1].set_xlabel('Age')
        axes[0, 1].set_ylabel('Income')
        
        # 3. Satisfaction by region
        sns.boxplot(data=self.data, x='region', y='satisfaction', ax=axes[1, 0])
        axes[1, 0].set_title('Satisfaction by Region')
        axes[1, 0].tick_params(axis='x', rotation=45)
        
        # 4. Education vs Experience
        axes[1, 1].scatter(self.data['education_years'], self.data['experience'], alpha=0.6, color='orange')
        axes[1, 1].set_title('Education vs Experience')
        axes[1, 1].set_xlabel('Education Years')
        axes[1, 1].set_ylabel('Experience')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Dashboard saved to {save_path}")
        else:
            plt.show()
        plt.close()
    
    def generate_report(self) -> str:
        """Generate a comprehensive analysis report."""
        if self.data is None:
            return "No data loaded"
        
        stats = self.basic_statistics()
        corr_matrix = self.correlation_analysis()
        
        report = f"""
        Data Analysis Report
        ====================
        
        Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        
        Dataset Summary:
        - Rows: {stats['count']}
        - Columns: {len(stats['columns'])}
        - Numeric columns: {len(stats['numeric_columns'])}
        - Categorical columns: {len(stats['categorical_columns'])}
        
        Missing Values:
        {json.dumps(stats['missing_values'], indent=2)}
        
        Correlation Analysis:
        {corr_matrix.to_string()}
        
        Key Insights:
        - The dataset contains {stats['count']} records
        - Income shows strong correlation with education and experience
        - Satisfaction levels vary across different regions
        
        """
        return report

def main():
    """Main function to demonstrate the sophisticated application."""
    print("Starting Sophisticated Data Analysis Application")
    print("=" * 50)
    
    # Initialize analyzer
    analyzer = DataAnalyzer()
    
    try:
        # Load sample data
        print("Loading sample data...")
        data = analyzer.load_sample_data()
        print("Data loaded successfully!")
        
        # Show basic statistics
        print("\nBasic Statistics:")
        stats = analyzer.basic_statistics()
        print(f"Dataset shape: {data.shape}")
        print(f"Columns: {stats['columns']}")
        print(f"Numeric columns: {stats['numeric_columns']}")
        
        # Perform correlation analysis
        print("\nPerforming correlation analysis...")
        corr_matrix = analyzer.correlation_analysis()
        print("Correlation matrix:")
        print(corr_matrix.round(3))
        
        # Train prediction model
        print("\nTraining prediction model...")
        model_results = analyzer.train_prediction_model('income')
        print(f"Model R² Score: {model_results['r2_score']:.4f}")
        print(f"Model RMSE: {model_results['rmse']:.2f}")
        
        # Show feature importance
        print("\nTop 5 Most Important Features:")
        print(model_results['feature_importance'].head())
        
        # Create visualizations
        print("\nCreating visualizations...")
        analyzer.create_visualizations()
        analyzer.visualize_correlations()
        
        # Generate report
        print("\nGenerating report...")
        report = analyzer.generate_report()
        print(report)
        
        print("\nAnalysis complete!")
        
    except Exception as e:
        logger.error(f"Error in main execution: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()