#!/usr/bin/env python3
"""
Social Media Analytics System - CSV-Based Analysis
Analysis without database dependency
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
import warnings
warnings.filterwarnings('ignore')

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class CSVAnalyzer:
    def __init__(self):
        self.data = {}
        
    def load_data(self):
        """Load data from processed CSV files"""
        try:
            logger.info("Loading data from CSV files...")
            
            self.data['users'] = pd.read_csv('data/processed_users.csv')
            self.data['posts'] = pd.read_csv('data/processed_posts.csv')
            self.data['interactions'] = pd.read_csv('data/processed_interactions.csv')
            
            logger.info(f"Loaded {len(self.data['users'])} users, {len(self.data['posts'])} posts, {len(self.data['interactions'])} interactions")
            return True
            
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            return False
    
    def platform_analysis(self):
        """Analyze platform performance"""
        logger.info("Analyzing platform performance...")
        
        platform_stats = self.data['posts'].groupby('platform').agg({
            'total_engagement': ['mean', 'sum', 'count'],
            'engagement_rate': 'mean',
            'views_count': 'mean'
        }).round(2)
        
        platform_stats.columns = ['_'.join(col) for col in platform_stats.columns]
        platform_stats.to_csv('data/platform_analysis_results.csv')
        
        print("\nPLATFORM PERFORMANCE ANALYSIS")
        print("=" * 40)
        print(platform_stats)
        
        return platform_stats
    
    def user_segmentation(self):
        """Perform user segmentation analysis"""
        logger.info("Performing user segmentation...")
        
        # Prepare features for clustering
        features = ['age', 'followers_count', 'following_count', 'follower_ratio', 'account_age_days']
        user_features = self.data['users'][features].fillna(self.data['users'][features].median())
        
        # Scale features
        scaler = StandardScaler()
        scaled_features = scaler.fit_transform(user_features)
        
        # Perform clustering
        kmeans = KMeans(n_clusters=5, random_state=42)
        clusters = kmeans.fit_predict(scaled_features)
        
        # Add cluster labels
        self.data['users']['segment'] = clusters
        
        # Analyze segments
        segment_analysis = self.data['users'].groupby('segment').agg({
            'age': 'mean',
            'followers_count': 'mean',
            'following_count': 'mean',
            'follower_ratio': 'mean',
            'user_id': 'count'
        }).round(2)
        
        segment_analysis.to_csv('data/user_segmentation_results.csv')
        
        print("\nUSER SEGMENTATION ANALYSIS")
        print("=" * 40)
        print(segment_analysis)
        
        return segment_analysis
    
    def engagement_analysis(self):
        """Analyze engagement patterns"""
        logger.info("Analyzing engagement patterns...")
        
        # Content type analysis
        content_analysis = self.data['posts'].groupby('content_type').agg({
            'total_engagement': ['mean', 'count'],
            'engagement_rate': 'mean'
        }).round(2)
        
        # Time-based analysis
        hourly_analysis = self.data['posts'].groupby('hour')['total_engagement'].mean().round(2)
        daily_analysis = self.data['posts'].groupby('day_of_week')['total_engagement'].mean().round(2)
        
        # Save results
        content_analysis.to_csv('data/content_type_analysis.csv')
        hourly_analysis.to_csv('data/hourly_engagement.csv')
        daily_analysis.to_csv('data/daily_engagement.csv')
        
        print("\nCONTENT TYPE PERFORMANCE")
        print("=" * 40)
        print(content_analysis)
        
        print("\nBEST POSTING HOURS")
        print("=" * 40)
        top_hours = hourly_analysis.nlargest(3)
        for hour, engagement in top_hours.items():
            print(f"{hour}:00 - {engagement:.1f} avg engagement")
        
        return {
            'content_analysis': content_analysis,
            'hourly_analysis': hourly_analysis,
            'daily_analysis': daily_analysis
        }
    
    def influencer_identification(self):
        """Identify top influencers"""
        logger.info("Identifying influencers...")
        
        # Calculate user engagement metrics
        user_posts = self.data['posts'].groupby('user_id').agg({
            'total_engagement': ['sum', 'mean'],
            'engagement_rate': 'mean',
            'post_id': 'count'
        })
        
        user_posts.columns = ['_'.join(col) for col in user_posts.columns]
        
        # Merge with user data
        influencer_data = pd.merge(
            self.data['users'][['user_id', 'username', 'followers_count']],
            user_posts,
            on='user_id'
        )
        
        # Calculate influencer score
        influencer_data['influencer_score'] = (
            influencer_data['total_engagement_mean'] * 0.4 +
            influencer_data['engagement_rate_mean'] * 0.3 +
            np.log1p(influencer_data['followers_count']) * 0.2 +
            influencer_data['post_id_count'] * 0.1
        )
        
        # Get top influencers
        top_influencers = influencer_data.nlargest(10, 'influencer_score')
        top_influencers.to_csv('data/top_influencers.csv', index=False)
        
        print("\nTOP INFLUENCERS")
        print("=" * 40)
        for _, influencer in top_influencers.head().iterrows():
            print(f"{influencer['username']}: {influencer['influencer_score']:.1f} score, {influencer['followers_count']} followers")
        
        return top_influencers
    
    def predictive_modeling(self):
        """Build engagement prediction model"""
        logger.info("Building engagement prediction model...")
        
        # Merge posts with user data for features
        model_data = pd.merge(
            self.data['posts'],
            self.data['users'][['user_id', 'followers_count', 'age']],
            on='user_id'
        )
        
        # Feature engineering
        model_data['content_length'] = model_data['content'].str.len()
        model_data['has_hashtags'] = (model_data['hashtag_count'] > 0).astype(int)
        
        # Select features
        features = ['hour', 'hashtag_count', 'content_length', 'followers_count', 'age', 'has_hashtags', 'views_count']
        X = model_data[features].fillna(0)
        y = model_data['total_engagement']
        
        # Train model
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = model.predict(X_test)
        r2 = r2_score(y_test, y_pred)
        
        # Feature importance
        feature_importance = pd.DataFrame({
            'feature': features,
            'importance': model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        feature_importance.to_csv('data/feature_importance.csv', index=False)
        
        print("\nENGAGEMENT PREDICTION MODEL")
        print("=" * 40)
        print(f"R² Score: {r2:.3f}")
        print("\nTop Features:")
        for _, row in feature_importance.head().iterrows():
            print(f"{row['feature']}: {row['importance']:.3f}")
        
        return {
            'r2_score': r2,
            'feature_importance': feature_importance
        }
    
    def generate_insights_report(self):
        """Generate comprehensive insights report"""
        logger.info("Generating insights report...")
        
        insights = []
        
        # Platform insights
        best_platform = self.data['posts'].groupby('platform')['total_engagement'].mean().idxmax()
        best_engagement = self.data['posts'].groupby('platform')['total_engagement'].mean().max()
        insights.append(f"Best performing platform: {best_platform} (avg {best_engagement:.0f} engagement)")
        
        # Content insights
        best_content = self.data['posts'].groupby('content_type')['total_engagement'].mean().idxmax()
        content_engagement = self.data['posts'].groupby('content_type')['total_engagement'].mean().max()
        insights.append(f"Best content type: {best_content} (avg {content_engagement:.0f} engagement)")
        
        # Timing insights
        peak_hour = self.data['posts'].groupby('hour')['total_engagement'].mean().idxmax()
        insights.append(f"Peak posting hour: {peak_hour}:00")
        
        # User insights
        total_users = len(self.data['users'])
        active_users = len(self.data['posts']['user_id'].unique())
        activity_rate = (active_users / total_users) * 100
        insights.append(f"User activity rate: {activity_rate:.1f}% ({active_users}/{total_users})")
        
        # Save report
        with open('data/insights_report.txt', 'w') as f:
            f.write("SOCIAL MEDIA ANALYTICS - INSIGHTS REPORT (CSV-Based)\n")
            f.write("=" * 60 + "\n\n")
            f.write("KEY INSIGHTS:\n")
            for i, insight in enumerate(insights, 1):
                f.write(f"{i}. {insight}\n")
        
        print("\nKEY INSIGHTS")
        print("=" * 40)
        for i, insight in enumerate(insights, 1):
            print(f"{i}. {insight}")
        
        return insights
    
    def run_complete_analysis(self):
        """Run the complete analysis pipeline"""
        logger.info("Starting complete CSV-based analysis...")
        
        try:
            if not self.load_data():
                return False
            
            # Run all analyses
            self.platform_analysis()
            self.user_segmentation()
            self.engagement_analysis()
            self.influencer_identification()
            self.predictive_modeling()
            self.generate_insights_report()
            
            logger.info("Complete CSV-based analysis finished successfully!")
            return True
            
        except Exception as e:
            logger.error(f"Error in analysis pipeline: {e}")
            return False

def main():
    """Main function"""
    print("Social Media Analytics - CSV-Based Analysis")
    print("=" * 50)
    
    analyzer = CSVAnalyzer()
    
    success = analyzer.run_complete_analysis()
    
    if success:
        print("\n" + "=" * 50)
        print("CSV-BASED ANALYSIS COMPLETED SUCCESSFULLY!")
        print("=" * 50)
        print("\nGenerated Files:")
        print("- data/platform_analysis_results.csv")
        print("- data/user_segmentation_results.csv") 
        print("- data/content_type_analysis.csv")
        print("- data/top_influencers.csv")
        print("- data/feature_importance.csv")
        print("- data/insights_report.txt")
    else:
        print("\n" + "=" * 50)
        print("CSV-BASED ANALYSIS FAILED!")
        print("=" * 50)

if __name__ == "__main__":
    main()