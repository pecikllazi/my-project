#!/usr/bin/env python3
"""
Social Media Analytics System - Database Loader
Loads processed data into MySQL database
"""

import pandas as pd
import mysql.connector
from mysql.connector import Error
import logging
from sqlalchemy import create_engine
import os
from datetime import datetime
import sys

# Setup logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class MySQLLoader:
    def __init__(self, host='localhost', user='root', password='password', database='social_media_analytics'):
        self.connection_params = {
            'host': host,
            'user': user,
            'password': 'P3qikllazi',
            'database': database
        }
        self.connection = None
        self.engine = None
        
    def connect_database(self):
        """Establish database connection"""
        try:
            # First try to connect without specifying database to create it if needed
            temp_params = self.connection_params.copy()
            temp_params.pop('database')
            temp_connection = mysql.connector.connect(**temp_params)
            cursor = temp_connection.cursor()
            
            # Create database if it doesn't exist
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.connection_params['database']}")
            cursor.close()
            temp_connection.close()
            
            # Now connect to the specific database
            self.connection = mysql.connector.connect(**self.connection_params)
            
            # Create SQLAlchemy engine for pandas integration
            connection_string = f"mysql+mysqlconnector://{self.connection_params['user']}:{self.connection_params['password']}@{self.connection_params['host']}/{self.connection_params['database']}"
            self.engine = create_engine(connection_string)
            
            logger.info("Database connection established successfully")
            return True
            
        except Error as e:
            logger.error(f"Error connecting to MySQL: {e}")
            return False
    
    def create_database_schema(self):
        """Create the database schema"""
        try:
            cursor = self.connection.cursor()
            
            # Schema creation SQL
            schema_sql = """
            -- Users table
            CREATE TABLE IF NOT EXISTS users (
                user_id VARCHAR(20) PRIMARY KEY,
                username VARCHAR(100) NOT NULL,
                email VARCHAR(255) UNIQUE NOT NULL,
                age INT,
                location VARCHAR(100),
                country VARCHAR(100),
                followers_count INT DEFAULT 0,
                following_count INT DEFAULT 0,
                account_created DATE,
                verified BOOLEAN DEFAULT FALSE,
                bio TEXT,
                age_group VARCHAR(20),
                follower_ratio DECIMAL(10,2),
                account_age_days INT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            );

            -- Posts table
            CREATE TABLE IF NOT EXISTS posts (
                post_id VARCHAR(30) PRIMARY KEY,
                user_id VARCHAR(20),
                platform VARCHAR(50),
                content_type VARCHAR(50),
                content TEXT,
                hashtags TEXT,
                post_date DATETIME,
                likes_count INT DEFAULT 0,
                comments_count INT DEFAULT 0,
                shares_count INT DEFAULT 0,
                views_count INT DEFAULT 0,
                engagement_rate DECIMAL(5,2),
                hour INT,
                day_of_week VARCHAR(20),
                month VARCHAR(20),
                hashtag_count INT,
                total_engagement INT,
                engagement_category VARCHAR(20),
                view_engagement_ratio DECIMAL(5,2),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
            );

            -- Interactions table
            CREATE TABLE IF NOT EXISTS interactions (
                interaction_id VARCHAR(30) PRIMARY KEY,
                user_id VARCHAR(20),
                post_id VARCHAR(30),
                interaction_type VARCHAR(50),
                interaction_time DATETIME,
                device_type VARCHAR(50),
                location VARCHAR(100),
                hour INT,
                day_of_week VARCHAR(20),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
                FOREIGN KEY (post_id) REFERENCES posts(post_id) ON DELETE CASCADE
            );

            -- Platform performance summary table
            CREATE TABLE IF NOT EXISTS platform_performance (
                id INT AUTO_INCREMENT PRIMARY KEY,
                platform VARCHAR(50),
                total_posts INT,
                avg_likes DECIMAL(10,2),
                avg_comments DECIMAL(10,2),
                avg_shares DECIMAL(10,2),
                avg_views DECIMAL(10,2),
                avg_engagement_rate DECIMAL(5,2),
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                UNIQUE KEY unique_platform (platform)
            );

            -- User engagement summary table
            CREATE TABLE IF NOT EXISTS user_engagement_summary (
                user_id VARCHAR(20) PRIMARY KEY,
                total_posts INT DEFAULT 0,
                total_interactions INT DEFAULT 0,
                avg_engagement_rate DECIMAL(5,2),
                most_active_platform VARCHAR(50),
                last_post_date DATETIME,
                engagement_score DECIMAL(10,2),
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
            );
            """
            
            # Execute schema statements
            for statement in schema_sql.split(';'):
                statement = statement.strip()
                if statement:
                    cursor.execute(statement)
            
            self.connection.commit()
            cursor.close()
            
            logger.info("Database schema created successfully")
            return True
            
        except Error as e:
            logger.error(f"Error creating database schema: {e}")
            return False
    
    def load_users_data(self):
        """Load users data into MySQL"""
        try:
            logger.info("Loading users data...")
            
            users_df = pd.read_csv('data/processed_users.csv')
            
            # Convert date columns
            users_df['account_created'] = pd.to_datetime(users_df['account_created']).dt.date
            
            # Handle NaN values
            users_df = users_df.fillna({
                'bio': '',
                'location': '',
                'country': '',
                'age_group': 'Unknown'
            })
            
            # Load data to MySQL
            users_df.to_sql('users', self.engine, if_exists='replace', index=False, method='multi')
            
            logger.info(f"Loaded {len(users_df)} users records")
            return True
            
        except Exception as e:
            logger.error(f"Error loading users data: {e}")
            return False
    
    def load_posts_data(self):
        """Load posts data into MySQL"""
        try:
            logger.info("Loading posts data...")
            
            posts_df = pd.read_csv('data/processed_posts.csv')
            
            # Convert datetime columns
            posts_df['post_date'] = pd.to_datetime(posts_df['post_date'])
            
            # Handle NaN values
            posts_df = posts_df.fillna({
                'content': '',
                'hashtags': '',
                'engagement_category': 'Low',
                'day_of_week': '',
                'month': ''
            })
            
            # Load data to MySQL
            posts_df.to_sql('posts', self.engine, if_exists='replace', index=False, method='multi')
            
            logger.info(f"Loaded {len(posts_df)} posts records")
            return True
            
        except Exception as e:
            logger.error(f"Error loading posts data: {e}")
            return False
    
    def load_interactions_data(self):
        """Load interactions data into MySQL"""
        try:
            logger.info("Loading interactions data...")
            
            interactions_df = pd.read_csv('data/processed_interactions.csv')
            
            # Convert datetime columns
            interactions_df['interaction_time'] = pd.to_datetime(interactions_df['interaction_time'])
            
            # Handle NaN values
            interactions_df = interactions_df.fillna({
                'location': '',
                'device_type': 'unknown',
                'day_of_week': ''
            })
            
            # Load data to MySQL in chunks for better performance
            chunk_size = 1000
            for i in range(0, len(interactions_df), chunk_size):
                chunk = interactions_df[i:i+chunk_size]
                chunk.to_sql('interactions', self.engine, if_exists='append', index=False, method='multi')
            
            logger.info(f"Loaded {len(interactions_df)} interactions records")
            return True
            
        except Exception as e:
            logger.error(f"Error loading interactions data: {e}")
            return False
    
    def update_summary_tables(self):
        """Update platform performance and user engagement summary tables"""
        try:
            logger.info("Updating summary tables...")
            
            cursor = self.connection.cursor()
            
            # Update platform performance
            platform_query = """
            INSERT INTO platform_performance (
                platform, total_posts, avg_likes, avg_comments, 
                avg_shares, avg_views, avg_engagement_rate
            )
            SELECT 
                platform,
                COUNT(*) as total_posts,
                AVG(likes_count) as avg_likes,
                AVG(comments_count) as avg_comments,
                AVG(shares_count) as avg_shares,
                AVG(views_count) as avg_views,
                AVG(engagement_rate) as avg_engagement_rate
            FROM posts
            GROUP BY platform
            ON DUPLICATE KEY UPDATE
                total_posts = VALUES(total_posts),
                avg_likes = VALUES(avg_likes),
                avg_comments = VALUES(avg_comments),
                avg_shares = VALUES(avg_shares),
                avg_views = VALUES(avg_views),
                avg_engagement_rate = VALUES(avg_engagement_rate),
                last_updated = CURRENT_TIMESTAMP
            """
            
            cursor.execute(platform_query)
            
            # Update user engagement summary
            user_summary_query = """
            INSERT INTO user_engagement_summary (
                user_id, total_posts, total_interactions, avg_engagement_rate,
                most_active_platform, last_post_date, engagement_score
            )
            SELECT 
                u.user_id,
                COALESCE(post_stats.total_posts, 0) as total_posts,
                COALESCE(interaction_stats.total_interactions, 0) as total_interactions,
                COALESCE(post_stats.avg_engagement_rate, 0) as avg_engagement_rate,
                post_stats.most_active_platform,
                post_stats.last_post_date,
                (COALESCE(post_stats.total_posts, 0) * 0.3 + COALESCE(interaction_stats.total_interactions, 0) * 0.7) as engagement_score
            FROM users u
            LEFT JOIN (
                SELECT 
                    user_id,
                    COUNT(*) as total_posts,
                    AVG(engagement_rate) as avg_engagement_rate,
                    MAX(post_date) as last_post_date,
                    (SELECT platform FROM posts p2 WHERE p2.user_id = p.user_id GROUP BY platform ORDER BY COUNT(*) DESC LIMIT 1) as most_active_platform
                FROM posts p
                GROUP BY user_id
            ) post_stats ON u.user_id = post_stats.user_id
            LEFT JOIN (
                SELECT 
                    user_id,
                    COUNT(*) as total_interactions
                FROM interactions
                GROUP BY user_id
            ) interaction_stats ON u.user_id = interaction_stats.user_id
            ON DUPLICATE KEY UPDATE
                total_posts = VALUES(total_posts),
                total_interactions = VALUES(total_interactions),
                avg_engagement_rate = VALUES(avg_engagement_rate),
                most_active_platform = VALUES(most_active_platform),
                last_post_date = VALUES(last_post_date),
                engagement_score = VALUES(engagement_score),
                last_updated = CURRENT_TIMESTAMP
            """
            
            cursor.execute(user_summary_query)
            
            self.connection.commit()
            cursor.close()
            
            logger.info("Summary tables updated successfully")
            return True
            
        except Error as e:
            logger.error(f"Error updating summary tables: {e}")
            return False
    
    def validate_data_integrity(self):
        """Validate data integrity after loading"""
        try:
            logger.info("Validating data integrity...")
            
            cursor = self.connection.cursor()
            
            # Check record counts
            validation_queries = {
                'users_count': "SELECT COUNT(*) FROM users",
                'posts_count': "SELECT COUNT(*) FROM posts",
                'interactions_count': "SELECT COUNT(*) FROM interactions"
            }
            
            results = {}
            for name, query in validation_queries.items():
                cursor.execute(query)
                results[name] = cursor.fetchone()[0]
            
            cursor.close()
            
            # Log validation results
            logger.info(f"Validation results: {results}")
            return results
            
        except Error as e:
            logger.error(f"Error during data validation: {e}")
            return None
    
    def close_connection(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            logger.info("Database connection closed")
    
    def run_complete_loading_pipeline(self):
        """Run the complete data loading pipeline"""
        logger.info("Starting complete data loading pipeline...")
        
        try:
            # Connect to database
            if not self.connect_database():
                return False
            
            # Create schema
            if not self.create_database_schema():
                return False
            
            # Load data
            if not self.load_users_data():
                return False
            
            if not self.load_posts_data():
                return False
            
            if not self.load_interactions_data():
                return False
            
            # Update summary tables
            if not self.update_summary_tables():
                logger.warning("Failed to update summary tables")
            
            # Validate data integrity
            validation_results = self.validate_data_integrity()
            if validation_results:
                logger.info("Data validation completed")
            
            logger.info("Data loading pipeline completed successfully!")
            return True
            
        except Exception as e:
            logger.error(f"Error in loading pipeline: {e}")
            return False
        
        finally:
            self.close_connection()

def main():
    """Main function to run the database loader"""
    print("Social Media Analytics - Database Loader")
    print("=" * 50)
    
    # Check if processed data files exist
    required_files = [
        'data/processed_users.csv',
        'data/processed_posts.csv',
        'data/processed_interactions.csv'
    ]
    
    missing_files = [f for f in required_files if not os.path.exists(f)]
    
    if missing_files:
        print("Error: Missing processed data files:")
        for file in missing_files:
            print(f"  - {file}")
        print("\nPlease run data_preprocessing.py first!")
        return False
    
    # Configuration - update these as needed
    DB_CONFIG = {
        'host': 'localhost',
        'user': 'root',
        'password': 'password',  # Change this to your MySQL password
        'database': 'social_media_analytics'
    }
    
    # Create loader instance
    loader = MySQLLoader(**DB_CONFIG)
    
    # Run the complete pipeline
    success = loader.run_complete_loading_pipeline()
    
    if success:
        print("\n" + "=" * 50)
        print("DATA LOADING COMPLETED SUCCESSFULLY!")
        print("=" * 50)
        print("\nDatabase tables created and populated:")
        print("- users: User profiles and demographics")
        print("- posts: Social media posts and metadata")
        print("- interactions: User interactions with posts")
        print("- platform_performance: Platform analytics")
        print("- user_engagement_summary: User engagement metrics")
        print("\nNext step: Run data_analysis.py for advanced analytics")
    else:
        print("\n" + "=" * 50)
        print("DATA LOADING FAILED!")
        print("=" * 50)
        print("Common issues to check:")
        print("1. MySQL server is running")
        print("2. Database credentials are correct")
        print("3. User has CREATE/INSERT permissions")
        print("4. Required data files exist in data/ directory")

if __name__ == "__main__":
    main()