import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

class UrbanTrafficOptimizer:
    """
    ML System for optimizing urban traffic flow and public transport routes
    Addresses SDG 11: Sustainable Cities and Communities
    """
    
    def __init__(self):
        self.kmeans = None
        self.regression_model = None
        self.scaler = StandardScaler()
        
    def generate_sample_data(self, n_samples=1000):
        """
        Generate synthetic urban traffic data simulating real-world scenarios
        """
        np.random.seed(42)
        
        data = {
            'hour_of_day': np.random.randint(0, 24, n_samples),
            'day_of_week': np.random.randint(0, 7, n_samples),
            'population_density': np.random.normal(5000, 2000, n_samples),
            'public_transport_stops': np.random.randint(1, 50, n_samples),
            'traffic_volume': np.random.normal(1000, 300, n_samples),
            'avg_speed': np.random.normal(30, 10, n_samples),
            'congestion_level': np.random.uniform(0, 1, n_samples),
            'co2_emissions': np.random.normal(150, 50, n_samples)
        }
        
        # Create correlations
        data['traffic_volume'] += data['hour_of_day'] * 20  # More traffic during peak hours
        data['avg_speed'] -= data['congestion_level'] * 25  # Lower speed with congestion
        data['co2_emissions'] += data['traffic_volume'] * 0.05  # Higher emissions with more traffic
        
        df = pd.DataFrame(data)
        
        # Ensure positive values
        df['avg_speed'] = df['avg_speed'].clip(5, 80)
        df['co2_emissions'] = df['co2_emissions'].clip(50, 400)
        
        return df
    
    def preprocess_data(self, df):
        """
        Preprocess the urban traffic data
        """
        features = ['hour_of_day', 'day_of_week', 'population_density', 
                   'public_transport_stops', 'traffic_volume']
        
        X = df[features]
        y = df[['avg_speed', 'congestion_level', 'co2_emissions']]
        
        # Scale features
        X_scaled = self.scaler.fit_transform(X)
        
        return X_scaled, y, features
    
    def cluster_urban_zones(self, X, n_clusters=4):
        """
        Use K-means clustering to identify different urban traffic patterns
        """
        self.kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        clusters = self.kmeans.fit_predict(X)
        
        return clusters
    
    def predict_traffic_metrics(self, X_train, X_test, y_train, y_test):
        """
        Build regression model to predict traffic metrics
        """
        self.regression_model = LinearRegression()
        self.regression_model.fit(X_train, y_train)
        
        y_pred = self.regression_model.predict(X_test)
        
        return y_pred
    
    def analyze_clusters(self, df, clusters):
        """
        Analyze characteristics of each cluster
        """
        df['cluster'] = clusters
        
        cluster_analysis = df.groupby('cluster').agg({
            'avg_speed': 'mean',
            'congestion_level': 'mean',
            'co2_emissions': 'mean',
            'traffic_volume': 'mean',
            'public_transport_stops': 'mean'
        }).round(2)
        
        return cluster_analysis
    
    def optimize_routes(self, cluster_analysis):
        """
        Provide optimization recommendations based on cluster analysis
        """
        recommendations = []
        
        for cluster_id in cluster_analysis.index:
            cluster_data = cluster_analysis.loc[cluster_id]
            
            if cluster_data['congestion_level'] > 0.7:
                rec = f"Cluster {cluster_id}: HIGH CONGESTION - Implement dedicated bus lanes and optimize traffic signals"
            elif cluster_data['public_transport_stops'] < 20:
                rec = f"Cluster {cluster_id}: LOW TRANSPORT ACCESS - Increase public transport frequency and add new stops"
            elif cluster_data['co2_emissions'] > 200:
                rec = f"Cluster {cluster_id}: HIGH EMISSIONS - Promote electric vehicles and improve cycling infrastructure"
            else:
                rec = f"Cluster {cluster_id}: MODERATE CONDITIONS - Maintain current optimization strategies"
                
            recommendations.append(rec)
            
        return recommendations
    
    def visualize_results(self, df, clusters, y_test, y_pred):
        """
        Create comprehensive visualizations of the analysis
        """
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        
        # Plot 1: Cluster visualization
        scatter = axes[0,0].scatter(df['hour_of_day'], df['traffic_volume'], 
                                   c=clusters, cmap='viridis', alpha=0.6)
        axes[0,0].set_xlabel('Hour of Day')
        axes[0,0].set_ylabel('Traffic Volume')
        axes[0,0].set_title('Urban Zones Clustering by Traffic Patterns')
        plt.colorbar(scatter, ax=axes[0,0])
        
        # Plot 2: Congestion vs Public Transport
        axes[0,1].scatter(df['public_transport_stops'], df['congestion_level'], 
                         c=clusters, cmap='viridis', alpha=0.6)
        axes[0,1].set_xlabel('Public Transport Stops')
        axes[0,1].set_ylabel('Congestion Level')
        axes[0,1].set_title('Congestion vs Public Transport Accessibility')
        
        # Plot 3: Prediction accuracy
        axes[1,0].scatter(y_test.iloc[:, 0], y_pred[:, 0], alpha=0.6)
        axes[1,0].plot([y_test.iloc[:, 0].min(), y_test.iloc[:, 0].max()], 
                      [y_test.iloc[:, 0].min(), y_test.iloc[:, 0].max()], 'r--')
        axes[1,0].set_xlabel('Actual Avg Speed')
        axes[1,0].set_ylabel('Predicted Avg Speed')
        axes[1,0].set_title('Prediction Accuracy: Average Speed')
        
        # Plot 4: CO2 Emissions by Cluster
        df.boxplot(column='co2_emissions', by='cluster', ax=axes[1,1])
        axes[1,1].set_title('CO2 Emissions Distribution by Cluster')
        axes[1,1].set_ylabel('CO2 Emissions')
        
        plt.tight_layout()
        plt.savefig('assets/clustering_results.png', dpi=300, bbox_inches='tight')
        plt.show()

def main():
    """
    Main execution function demonstrating the urban traffic optimization system
    """
    print("🚦 AI for Sustainable Development: SDG 11 - Urban Traffic Optimization")
    print("=" * 70)
    
    # Initialize the optimizer
    optimizer = UrbanTrafficOptimizer()
    
    # Generate and load data
    print("📊 Generating urban traffic dataset...")
    df = optimizer.generate_sample_data(1500)
    print(f"Dataset created with {len(df)} records")
    
    # Preprocess data
    X, y, features = optimizer.preprocess_data(df)
    print(f"Features used: {', '.join(features)}")
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Perform clustering
    print("🔍 Performing urban zone clustering...")
    clusters = optimizer.cluster_urban_zones(X, n_clusters=4)
    df['cluster'] = clusters
    
    # Analyze clusters
    cluster_analysis = optimizer.analyze_clusters(df, clusters)
    print("\n📈 Cluster Analysis:")
    print(cluster_analysis)
    
    # Generate optimization recommendations
    recommendations = optimizer.optimize_routes(cluster_analysis)
    print("\n💡 Optimization Recommendations:")
    for rec in recommendations:
        print(f"  • {rec}")
    
    # Build prediction model
    print("\n🤖 Training traffic metrics prediction model...")
    y_pred = optimizer.predict_traffic_metrics(X_train, X_test, y_train, y_test)
    
    # Calculate model performance
    mae_speed = mean_absolute_error(y_test.iloc[:, 0], y_pred[:, 0])
    r2_speed = r2_score(y_test.iloc[:, 0], y_pred[:, 0])
    
    print(f"\n📊 Model Performance:")
    print(f"  • Average Speed Prediction - MAE: {mae_speed:.2f}, R²: {r2_speed:.2f}")
    
    # Calculate sustainability impact
    avg_emissions_reduction = cluster_analysis['co2_emissions'].max() - cluster_analysis['co2_emissions'].min()
    avg_congestion_reduction = cluster_analysis['congestion_level'].max() - cluster_analysis['congestion_level'].min()
    
    print(f"\n🌱 Potential Sustainability Impact:")
    print(f"  • CO2 Emissions Reduction Potential: {avg_emissions_reduction:.1f} units")
    print(f"  • Congestion Reduction Potential: {avg_congestion_reduction:.2f} points")
    print(f"  • Urban Zones Identified: {len(cluster_analysis)} distinct patterns")
    
    # Visualize results
    print("\n📈 Generating visualizations...")
    optimizer.visualize_results(df, clusters, y_test, y_pred)
    
    print("\n✅ Urban Traffic Optimization Analysis Complete!")
    print("💡 This AI solution supports SDG 11 by enabling data-driven urban planning")

if __name__ == "__main__":
    main()