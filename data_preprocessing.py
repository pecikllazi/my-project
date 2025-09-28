#!/usr/bin/env python3
"""
Social Media Analytics System - Data Preprocessing Module
ETL pipeline for cleaning, transforming and preparing data
"""

import pandas as pd
import numpy as np
import json
import re
from datetime import datetime
import logging

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SocialMediaETL:
    def __init__(self):
        self.processed_data = {}
        
    def extract_data(self):
        """Extract data from CSV files"""
        try:
            logger.info("Starting data extraction...")
            
            # Load datasets
            self.users_df = pd.read_csv('data/users.csv')
            self.posts_df = pd.read_csv('data/posts.csv')
            self.interactions_df = pd.read_csv('data/interactions.csv')
            
            # Load streaming data
            streaming_data = []
            with open('data/streaming_data.json', 'r') as f:
                for line in f:
                    streaming_data.append(json.loads(line))
            self.streaming_df = pd.DataFrame(streaming_data)
            
            logger.info("Data extraction completed successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error during extraction: {e}")
            return False
    
    def clean_users_data(self):
        """Clean and validate users data"""
        logger.info("Cleaning users data...")
        
        # Remove duplicates
        initial_count = len(self.users_df)
        self.users_df = self.users_df.drop_duplicates(subset=['user_id'])
        logger.info(f"Removed {initial_count - len(self.users_df)} duplicate users")
        
        # Clean email format
        self.users_df['email'] = self.users_df['email'].str.lower().str.strip()
        
        # Validate age ranges
        self.users_df['age'] = self.users_df['age'].clip(lower=13, upper=100)
        
        # Create age groups
        self.users_df['age_group'] = pd.cut(self.users_df['age'], 
                                           bins=[0, 18, 25, 35, 45, 55, 100],
                                           labels=['<18', '18-25', '26-35', '36-45', '46-55', '55+'])
        
        # Calculate follower-to-following ratio
        self.users_df['follower_ratio'] = (
            self.users_df['followers_count'] / 
            (self.users_df['following_count'] + 1)
        ).round(2)
        
        # Parse account creation date
        self.users_df['account_created'] = pd.to_datetime(self.users_df['account_created'])
        self.users_df['account_age_days'] = (
            datetime.now() - self.users_df['account_created']
        ).dt.days
        
        return self.users_df
    
    def clean_posts_data(self):
        """Clean and transform posts data"""
        logger.info("Cleaning posts data...")
        
        # Parse dates
        self.posts_df['post_date'] = pd.to_datetime(self.posts_df['post_date'])
        
        # Extract time features
        self.posts_df['hour'] = self.posts_df['post_date'].dt.hour
        self.posts_df['day_of_week'] = self.posts_df['post_date'].dt.day_name()
        self.posts_df['month'] = self.posts_df['post_date'].dt.month_name()
        
        # Clean hashtags
        self.posts_df['hashtags'] = self.posts_df['hashtags'].fillna('')
        self.posts_df['hashtag_count'] = self.posts_df['hashtags'].apply(
            lambda x: len([h for h in str(x).split(',') if h.strip()])
        )
        
        # Calculate total engagement
        self.posts_df['total_engagement'] = (
            self.posts_df['likes_count'] + 
            self.posts_df['comments_count'] + 
            self.posts_df['shares_count']
        )
        
        # Create engagement categories
        self.posts_df['engagement_category'] = pd.cut(
            self.posts_df['total_engagement'],
            bins=[0, 10, 50, 200, float('inf')],
            labels=['Low', 'Medium', 'High', 'Viral']
        )
        
        # Calculate views-to-engagement ratio
        self.posts_df['view_engagement_ratio'] = (
            self.posts_df['total_engagement'] / 
            (self.posts_df['views_count'] + 1) * 100
        ).round(2)
        
        return self.posts_df
    
    def clean_interactions_data(self):
        """Clean and process interactions data"""
        logger.info("Cleaning interactions data...")
        
        # Parse interaction time
        self.interactions_df['interaction_time'] = pd.to_datetime(self.interactions_df['interaction_time'])
        
        # Extract time features
        self.interactions_df['hour'] = self.interactions_df['interaction_time'].dt.hour
        self.interactions_df['day_of_week'] = self.interactions_df['interaction_time'].dt.day_name()
        
        # Remove invalid interactions (where post_id doesn't exist)
        valid_post_ids = set(self.posts_df['post_id'])
        initial_count = len(self.interactions_df)
        self.interactions_df = self.interactions_df[
            self.interactions_df['post_id'].isin(valid_post_ids)
        ]
        logger.info(f"Removed {initial_count - len(self.interactions_df)} invalid interactions")
        
        return self.interactions_df
    
    def create_aggregated_views(self):
        """Create aggregated data views for analysis"""
        logger.info("Creating aggregated views...")
        
        # User engagement summary
        user_engagement = self.interactions_df.groupby('user_id').agg({
            'interaction_id': 'count',
            'interaction_type': lambda x: x.value_counts().to_dict(),
            'interaction_time': ['min', 'max']
        }).round(2)
        
        user_engagement.columns = ['total_interactions', 'interaction_types', 'first_interaction', 'last_interaction']
        self.processed_data['user_engagement'] = user_engagement
        
        # Platform performance
        platform_stats = self.posts_df.groupby('platform').agg({
            'likes_count': ['mean', 'sum', 'std'],
            'comments_count': ['mean', 'sum'],
            'shares_count': ['mean', 'sum'],
            'views_count': ['mean', 'sum'],
            'engagement_rate': 'mean',
            'post_id': 'count'
        }).round(2)
        
        platform_stats.columns = ['_'.join(col).strip() for col in platform_stats.columns]
        self.processed_data['platform_performance'] = platform_stats
        
        # Content type analysis
        content_analysis = self.posts_df.groupby('content_type').agg({
            'total_engagement': ['mean', 'median', 'std'],
            'view_engagement_ratio': 'mean',
            'post_id': 'count'
        }).round(2)
        
        content_analysis.columns = ['_'.join(col).strip() for col in content_analysis.columns]
        self.processed_data['content_analysis'] = content_analysis
        
        # Time-based analysis
        hourly_activity = self.interactions_df.groupby('hour').size().reset_index(name='activity_count')
        self.processed_data['hourly_activity'] = hourly_activity
        
        daily_activity = self.interactions_df.groupby('day_of_week').size().reset_index(name='activity_count')
        self.processed_data['daily_activity'] = daily_activity
        
    def save_processed_data(self):
        """Save cleaned and processed data"""
        logger.info("Saving processed data...")
        
        # Save cleaned datasets
        self.users_df.to_csv('data/processed_users.csv', index=False)
        self.posts_df.to_csv('data/processed_posts.csv', index=False)
        self.interactions_df.to_csv('data/processed_interactions.csv', index=False)
        
        # Save aggregated views
        for name, df in self.processed_data.items():
            df.to_csv(f'data/{name}.csv')
        
        logger.info("Processed data saved successfully")
    
    def run_etl_pipeline(self):
        """Run the complete ETL pipeline"""
        logger.info("Starting ETL Pipeline...")
        
        # Extract
        if not self.extract_data():
            return False
        
        # Transform
        self.clean_users_data()
        self.clean_posts_data()
        self.clean_interactions_data()
        self.create_aggregated_views()
        
        # Load
        self.save_processed_data()
        
        logger.info("ETL Pipeline completed successfully!")
        return True
    
    def generate_data_quality_report(self):
        """Generate data quality report"""
        logger.info("Generating data quality report...")
        
        report = {
            'users': {
                'total_records': len(self.users_df),
                'missing_emails': self.users_df['email'].isnull().sum(),
                'duplicate_usernames': self.users_df['username'].duplicated().sum(),
                'age_range': f"{self.users_df['age'].min()}-{self.users_df['age'].max()}"
            },
            'posts': {
                'total_records': len(self.posts_df),
                'platforms': self.posts_df['platform'].nunique(),
                'content_types': self.posts_df['content_type'].nunique(),
                'date_range': f"{self.posts_df['post_date'].min()} to {self.posts_df['post_date'].max()}"
            },
            'interactions': {
                'total_records': len(self.interactions_df),
                'unique_users': self.interactions_df['user_id'].nunique(),
                'unique_posts': self.interactions_df['post_id'].nunique(),
                'interaction_types': list(self.interactions_df['interaction_type'].unique())
            }
        }
        
        # Save report
        with open('data/data_quality_report.json', 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        return report

def main():
    """Run ETL pipeline"""
    etl = SocialMediaETL()
    
    if etl.run_etl_pipeline():
        report = etl.generate_data_quality_report()
        print("\nData Quality Report:")
        print(json.dumps(report, indent=2, default=str))
    else:
        print("ETL Pipeline failed!")

if __name__ == "__main__":
    main()