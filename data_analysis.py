#!/usr/bin/env python3
"""
Social Media Analytics System - Data Analysis Module
Advanced analytics and machine learning for social media data
"""

import pandas as pd
import numpy as np
import mysql.connector
from sqlalchemy import create_engine
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score
import warnings
warnings.filterwarnings('ignore')

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SocialMediaAnalyzer:
    def __init__(self, db_config):
        self.db_config = db_config
        self.engine = None
        self.data = {}
        
    def connect_database(self):
        """Connect to MySQL database"""
        try:
            connection_string = f"mysql+mysqlconnector://{self.db_config['user']}:{self.db_config['password']}@{self.db_config['host']}/{self.db_config['database']}"
            self.engine = create_engine(connection_string)
            logger.info("Database connection established")
            return True
        except Exception as e:
            logger.error(f"Database connection failed: {e}")
            return False
    
    def load_data(self):
        """Load data from MySQL database"""
        try:
            logger.info("Loading data from database...")
            
            queries = {
                'users': "SELECT * FROM users",
                'posts': "SELECT * FROM posts", 
                'interactions': "SELECT * FROM interactions",
                'platform_performance': "SELECT * FROM platform_performance",
                'user_engagement_summary': "SELECT * FROM user_engagement_summary"
            }
            
            for table, query in queries.items():
                self.data[table] = pd.read_sql(query, self.engine)
                logger.info(f"Loaded {len(self.data[table])} records from {table}")
            
            return True
            
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            return False
    
    def user_segmentation_analysis(self):
        """Perform user segmentation using clustering"""
        logger.info("Performing user segmentation analysis...")
        
        try:
            # Prepare features for clustering
            users_features = self.data['users'][['age', 'followers_count', 'following_count', 
                                               'follower_ratio', 'account_age_days']].copy()
            
            # Handle missing values
            users_features = users_features.fillna(users_features.median())
            
            # Scale features
            scaler = StandardScaler()
            users_scaled = scaler.fit_transform(users_features)
            
            # Perform K-means clustering
            kmeans = KMeans(n_clusters=5, random_state=42)
            clusters = kmeans.fit_predict(users_scaled)
            
            # Add cluster labels to users data
            self.data['users']['user_segment'] = clusters
            
            # Analyze cluster characteristics
            cluster_analysis = self.data['users'].groupby('user_segment').agg({
                'age': ['mean', 'std'],
                'followers_count': ['mean', 'median'],
                'following_count': ['mean', 'median'],
                'follower_ratio': 'mean',
                'account_age_days': 'mean',
                'user_id': 'count'
            }).round(2)
            
            # Save cluster analysis
            cluster_analysis.to_csv('data/user_segments_analysis.csv')
            
            logger.info("User segmentation completed. 5 segments identified.")
            return cluster_analysis
            
        except Exception as e:
            logger.error(f"Error in user segmentation: {e}")
            return None
    
    def engagement_prediction_model(self):
        """Build model to predict post engagement"""
        logger.info("Building engagement prediction model...")
        
        try:
            # Merge posts with user data
            posts_with_users = pd.merge(
                self.data['posts'], 
                self.data['users'][['user_id', 'followers_count', 'age', 'verified']], 
                on='user_id'
            )
            
            # Feature engineering
            posts_with_users['content_length'] = posts_with_users['content'].str.len()
            posts_with_users['has_hashtags'] = (posts_with_users['hashtag_count'] > 0).astype(int)
            posts_with_users['is_verified'] = posts_with_users['verified'].astype(int)
            
            # Select features for prediction
            feature_columns = ['hour', 'hashtag_count', 'content_length', 'followers_count', 
                             'age', 'has_hashtags', 'is_verified', 'views_count']
            
            # Prepare data
            X = posts_with_users[feature_columns].fillna(0)
            y = posts_with_users['total_engagement']
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            # Train model
            model = RandomForestRegressor(n_estimators=100, random_state=42)
            model.fit(X_train, y_train)
            
            # Make predictions
            y_pred = model.predict(X_test)
            
            # Evaluate model
            mse = mean_squared_error(y_test, y_pred)
            r2 = r2_score(y_test, y_pred)
            
            # Feature importance
            feature_importance = pd.DataFrame({
                'feature': feature_columns,
                'importance': model.feature_importances_
            }).sort_values('importance', ascending=False)
            
            # Save results
            feature_importance.to_csv('data/engagement_model_features.csv', index=False)
            
            results = {
                'mse': mse,
                'r2_score': r2,
                'feature_importance': feature_importance
            }
            
            logger.info(f"Engagement prediction model trained. R² Score: {r2:.3f}")
            return results
            
        except Exception as e:
            logger.error(f"Error building engagement model: {e}")
            return None
    
    def content_performance_analysis(self):
        """Analyze content performance across different dimensions"""
        logger.info("Performing content performance analysis...")
        
        try:
            analyses = {}
            
            # Platform performance analysis
            platform_analysis = self.data['posts'].groupby('platform').agg({
                'total_engagement': ['mean', 'median', 'std', 'count'],
                'views_count': 'mean',
                'engagement_rate': 'mean'
            }).round(2)
            analyses['platform_performance'] = platform_analysis
            
            # Content type analysis
            content_analysis = self.data['posts'].groupby('content_type').agg({
                'total_engagement': ['mean', 'median'],
                'view_engagement_ratio': 'mean',
                'post_id': 'count'
            }).round(2)
            analyses['content_type_performance'] = content_analysis
            
            # Time-based analysis
            hourly_analysis = self.data['posts'].groupby('hour').agg({
                'total_engagement': 'mean',
                'post_id': 'count'
            }).round(2)
            analyses['hourly_performance'] = hourly_analysis
            
            # Day of week analysis
            daily_analysis = self.data['posts'].groupby('day_of_week').agg({
                'total_engagement': 'mean',
                'engagement_rate': 'mean',
                'post_id': 'count'
            }).round(2)
            analyses['daily_performance'] = daily_analysis
            
            # Hashtag effectiveness
            hashtag_analysis = self.data['posts'].groupby(
                pd.cut(self.data['posts']['hashtag_count'], bins=[0, 0, 2, 5, 10], labels=['None', '1-2', '3-5', '6+'])
            )['total_engagement'].agg(['mean', 'count']).round(2)
            analyses['hashtag_effectiveness'] = hashtag_analysis
            
            # Save all analyses
            for name, analysis in analyses.items():
                analysis.to_csv(f'data/{name}.csv')
            
            logger.info("Content performance analysis completed")
            return analyses
            
        except Exception as e:
            logger.error(f"Error in content performance analysis: {e}")
            return None
    
    def user_behavior_patterns(self):
        """Analyze user behavior patterns"""
        logger.info("Analyzing user behavior patterns...")
        
        try:
            # Interaction patterns by time
            hourly_interactions = self.data['interactions'].groupby('hour').size().reset_index(name='count')
            daily_interactions = self.data['interactions'].groupby('day_of_week').size().reset_index(name='count')
            
            # Device usage patterns
            device_analysis = self.data['interactions'].groupby('device_type').agg({
                'interaction_id': 'count',
                'interaction_type': lambda x: x.value_counts().to_dict()
            })
            
            # User engagement patterns
            user_patterns = self.data['interactions'].groupby('user_id').agg({
                'interaction_id': 'count',
                'interaction_type': lambda x: x.mode().iloc[0] if len(x.mode()) > 0 else 'like',
                'hour': lambda x: x.mode().iloc[0] if len(x.mode()) > 0 else 12
            }).rename(columns={
                'interaction_id': 'total_interactions',
                'interaction_type': 'preferred_interaction',
                'hour': 'most_active_hour'
            })
            
            # Age group behavior
            users_with_interactions = pd.merge(
                self.data['interactions'], 
                self.data['users'][['user_id', 'age_group']], 
                on='user_id'
            )
            
            age_group_behavior = users_with_interactions.groupby('age_group').agg({
                'interaction_type': lambda x: x.value_counts().to_dict(),
                'hour': lambda x: x.value_counts().head(3).to_dict(),
                'device_type': lambda x: x.value_counts().to_dict()
            })
            
            # Save results
            hourly_interactions.to_csv('data/hourly_interaction_patterns.csv', index=False)
            daily_interactions.to_csv('data/daily_interaction_patterns.csv', index=False)
            device_analysis.to_csv('data/device_usage_patterns.csv')
            user_patterns.to_csv('data/user_engagement_patterns.csv')
            age_group_behavior.to_csv('data/age_group_behavior.csv')
            
            results = {
                'hourly_patterns': hourly_interactions,
                'daily_patterns': daily_interactions,
                'device_usage': device_analysis,
                'user_patterns': user_patterns,
                'age_group_behavior': age_group_behavior
            }
            
            logger.info("User behavior pattern analysis completed")
            return results
            
        except Exception as e:
            logger.error(f"Error in behavior pattern analysis: {e}")
            return None
    
    def influencer_identification(self):
        """Identify potential influencers based on engagement metrics"""
        logger.info("Identifying potential influencers...")
        
        try:
            # Calculate comprehensive engagement metrics for users
            user_posts = self.data['posts'].groupby('user_id').agg({
                'total_engagement': ['sum', 'mean', 'std'],
                'views_count': 'sum',
                'engagement_rate': 'mean',
                'post_id': 'count'
            }).round(2)
            
            # Flatten column names
            user_posts.columns = ['_'.join(col).strip() for col in user_posts.columns]
            
            # Merge with user data
            influencer_metrics = pd.merge(
                self.data['users'][['user_id', 'username', 'followers_count', 'verified']], 
                user_posts, 
                on='user_id'
            )
            
            # Calculate influencer score
            influencer_metrics['influencer_score'] = (
                (influencer_metrics['total_engagement_mean'] * 0.4) +
                (influencer_metrics['engagement_rate_mean'] * 0.3) +
                (np.log1p(influencer_metrics['followers_count']) * 0.2) +
                (influencer_metrics['post_id_count'] * 0.1)
            )
            
            # Filter for active users (minimum 5 posts)
            active_influencers = influencer_metrics[
                influencer_metrics['post_id_count'] >= 5
            ].sort_values('influencer_score', ascending=False)
            
            # Top influencers by category
            top_overall = active_influencers.head(20)
            top_engagement_rate = active_influencers.nlargest(20, 'engagement_rate_mean')
            top_total_engagement = active_influencers.nlargest(20, 'total_engagement_sum')
            
            # Save results
            top_overall.to_csv('data/top_influencers_overall.csv', index=False)
            top_engagement_rate.to_csv('data/top_influencers_engagement_rate.csv', index=False)
            top_total_engagement.to_csv('data/top_influencers_total_engagement.csv', index=False)
            
            results = {
                'top_overall': top_overall,
                'top_engagement_rate': top_engagement_rate,
                'top_total_engagement': top_total_engagement
            }
            
            logger.info(f"Identified top influencers. Overall top performer: {top_overall.iloc[0]['username']}")
            return results
            
        except Exception as e:
            logger.error(f"Error in influencer identification: {e}")
            return None
    
    def generate_insights_report(self):
        """Generate comprehensive insights report"""
        logger.info("Generating comprehensive insights report...")
        
        try:
            insights = []
            
            # Platform insights
            platform_performance = self.data['platform_performance']
            if not platform_performance.empty:
                best_platform = platform_performance.loc[platform_performance['avg_engagement_rate'].idxmax()]
                insights.append(f"Best performing platform: {best_platform['platform']} with {best_platform['avg_engagement_rate']:.2f}% engagement rate")
            
            # User demographics
            age_distribution = self.data['users']['age_group'].value_counts()
            most_common_age = age_distribution.index[0]
            insights.append(f"Most common user age group: {most_common_age} ({age_distribution.iloc[0]} users)")
            
            # Content insights
            if 'posts' in self.data:
                best_content_type = self.data['posts'].groupby('content_type')['total_engagement'].mean().idxmax()
                avg_engagement = self.data['posts'].groupby('content_type')['total_engagement'].mean().max()
                insights.append(f"Best performing content type: {best_content_type} (avg {avg_engagement:.0f} engagements)")
            
            # Timing insights
            if 'interactions' in self.data:
                peak_hour = self.data['interactions']['hour'].mode().iloc[0]
                peak_day = self.data['interactions']['day_of_week'].mode().iloc[0]
                insights.append(f"Peak activity time: {peak_hour}:00 on {peak_day}")
            
            # Engagement patterns
            total_users = len(self.data['users'])
            active_users = len(self.data['posts']['user_id'].unique())
            activity_rate = (active_users / total_users) * 100
            insights.append(f"User activity rate: {activity_rate:.1f}% ({active_users}/{total_users} users are active posters)")
            
            # Device preferences
            if 'interactions' in self.data:
                device_distribution = self.data['interactions']['device_type'].value_counts(normalize=True) * 100
                top_device = device_distribution.index[0]
                device_pct = device_distribution.iloc[0]
                insights.append(f"Most used device: {top_device} ({device_pct:.1f}% of interactions)")
            
            # Save insights report
            report = {
                'generated_at': pd.Timestamp.now().isoformat(),
                'total_users': len(self.data['users']),
                'total_posts': len(self.data['posts']),
                'total_interactions': len(self.data['interactions']),
                'key_insights': insights
            }
            
            with open('data/insights_report.txt', 'w') as f:
                f.write("SOCIAL MEDIA ANALYTICS - INSIGHTS REPORT\n")
                f.write("=" * 50 + "\n\n")
                f.write(f"Generated: {report['generated_at']}\n\n")
                f.write("SUMMARY STATISTICS:\n")
                f.write(f"Total Users: {report['total_users']:,}\n")
                f.write(f"Total Posts: {report['total_posts']:,}\n")
                f.write(f"Total Interactions: {report['total_interactions']:,}\n\n")
                f.write("KEY INSIGHTS:\n")
                for i, insight in enumerate(insights, 1):
                    f.write(f"{i}. {insight}\n")
            
            logger.info("Insights report generated and saved to data/insights_report.txt")
            return report
            
        except Exception as e:
            logger.error(f"Error generating insights report: {e}")
            return None
    
    def run_complete_analysis(self):
        """Run the complete analysis pipeline"""
        logger.info("Starting complete analysis pipeline...")
        
        try:
            # Connect and load data
            if not self.connect_database():
                return False
                
            if not self.load_data():
                return False
            
            # Run all analyses
            results = {}
            
            # User segmentation
            results['user_segments'] = self.user_segmentation_analysis()
            
            # Engagement prediction
            results['engagement_model'] = self.engagement_prediction_model()
            
            # Content performance
            results['content_performance'] = self.content_performance_analysis()
            
            # User behavior patterns
            results['behavior_patterns'] = self.user_behavior_patterns()
            
            # Influencer identification
            results['influencers'] = self.influencer_identification()
            
            # Generate insights report
            results['insights'] = self.generate_insights_report()
            
            logger.info("Complete analysis pipeline finished successfully!")
            return results
            
        except Exception as e:
            logger.error(f"Error in analysis pipeline: {e}")
            return False

def main():
    """Main function to run the data analyzer"""
    print("Social Media Analytics - Data Analysis Module")
    print("=" * 50)
    
    # Database configuration
    DB_CONFIG = {
        'host': 'localhost',
        'user': 'root',
        'password': 'password',  # Change this to your MySQL password
        'database': 'social_media_analytics'
    }
    
    # Create analyzer instance
    analyzer = SocialMediaAnalyzer(DB_CONFIG)
    
    # Run the complete analysis
    results = analyzer.run_complete_analysis()
    
    if results:
        print("\n" + "=" * 50)
        print("DATA ANALYSIS COMPLETED SUCCESSFULLY!")
        print("=" * 50)
        print("\nGenerated Files:")
        print("- data/user_segments_analysis.csv")
        print("- data/engagement_model_features.csv")
        print("- data/platform_performance.csv")
        print("- data/content_type_performance.csv")
        print("- data/hourly_performance.csv")
        print("- data/daily_performance.csv")
        print("- data/top_influencers_overall.csv")
        print("- data/insights_report.txt")
        print("\nNext step: Run the visualization module!")
    else:
        print("\n" + "=" * 50)
        print("DATA ANALYSIS FAILED!")
        print("=" * 50)
        print("Please check the logs for error details")

if __name__ == "__main__":
    main()