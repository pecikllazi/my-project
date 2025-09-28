#!/usr/bin/env python3
"""
Social Media Analytics System - Data Collection Module
Generates synthetic social media data for analysis
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
from faker import Faker
import json
import os

class SocialMediaDataGenerator:
    def __init__(self):
        self.fake = Faker()
        self.platforms = ['Twitter', 'Instagram', 'Facebook', 'TikTok', 'LinkedIn']
        self.content_types = ['photo', 'video', 'text', 'link', 'story']
        self.hashtags = ['#social', '#media', '#marketing', '#business', '#lifestyle', 
                        '#technology', '#travel', '#food', '#fitness', '#education']
        
    def generate_users(self, num_users=1000):
        """Generate user data"""
        users = []
        for i in range(num_users):
            user = {
                'user_id': f"user_{i+1:04d}",
                'username': self.fake.user_name(),
                'email': self.fake.email(),
                'age': random.randint(18, 65),
                'location': self.fake.city(),
                'country': self.fake.country(),
                'followers_count': random.randint(10, 10000),
                'following_count': random.randint(5, 2000),
                'account_created': self.fake.date_between(start_date='-2y', end_date='today'),
                'verified': random.choice([True, False]),
                'bio': self.fake.text(max_nb_chars=100)
            }
            users.append(user)
        return pd.DataFrame(users)
    
    def generate_posts(self, num_posts=5000):
        """Generate posts data"""
        posts = []
        for i in range(num_posts):
            post_date = self.fake.date_time_between(start_date='-30d', end_date='now')
            post = {
                'post_id': f"post_{i+1:05d}",
                'user_id': f"user_{random.randint(1, 1000):04d}",
                'platform': random.choice(self.platforms),
                'content_type': random.choice(self.content_types),
                'content': self.fake.text(max_nb_chars=280),
                'hashtags': ','.join(random.sample(self.hashtags, random.randint(0, 3))),
                'post_date': post_date,
                'likes_count': random.randint(0, 1000),
                'comments_count': random.randint(0, 100),
                'shares_count': random.randint(0, 50),
                'views_count': random.randint(100, 10000),
                'engagement_rate': round(random.uniform(0.1, 15.0), 2)
            }
            posts.append(post)
        return pd.DataFrame(posts)
    
    def generate_interactions(self, num_interactions=15000):
        """Generate user interactions data"""
        interactions = []
        interaction_types = ['like', 'comment', 'share', 'view', 'click']
        
        for i in range(num_interactions):
            interaction = {
                'interaction_id': f"int_{i+1:06d}",
                'user_id': f"user_{random.randint(1, 1000):04d}",
                'post_id': f"post_{random.randint(1, 5000):05d}",
                'interaction_type': random.choice(interaction_types),
                'interaction_time': self.fake.date_time_between(start_date='-30d', end_date='now'),
                'device_type': random.choice(['mobile', 'desktop', 'tablet']),
                'location': self.fake.city()
            }
            interactions.append(interaction)
        return pd.DataFrame(interactions)
    
    def generate_streaming_data(self, output_file="streaming_data.json", num_records=100):
        """Generate streaming data in JSON format"""
        streaming_data = []
        for i in range(num_records):
            record = {
                'timestamp': datetime.now().isoformat(),
                'user_id': f"user_{random.randint(1, 1000):04d}",
                'platform': random.choice(self.platforms),
                'action': random.choice(['post_create', 'like', 'comment', 'share', 'follow']),
                'metadata': {
                    'content_type': random.choice(self.content_types),
                    'engagement_score': round(random.uniform(0.1, 10.0), 2)
                }
            }
            streaming_data.append(record)
        
        with open(output_file, 'w') as f:
            for record in streaming_data:
                f.write(json.dumps(record) + '\n')
        
        return streaming_data

def main():
    """Generate all datasets"""
    print("Generating Social Media Analytics Dataset...")
    
    # Create data directory
    os.makedirs('data', exist_ok=True)
    
    generator = SocialMediaDataGenerator()
    
    # Generate datasets
    print("Generating users data...")
    users_df = generator.generate_users(1000)
    users_df.to_csv('data/users.csv', index=False)
    
    print("Generating posts data...")
    posts_df = generator.generate_posts(5000)
    posts_df.to_csv('data/posts.csv', index=False)
    
    print("Generating interactions data...")
    interactions_df = generator.generate_interactions(15000)
    interactions_df.to_csv('data/interactions.csv', index=False)
    
    print("Generating streaming data...")
    generator.generate_streaming_data('data/streaming_data.json', 1000)
    
    print("\nDataset Summary:")
    print(f"Users: {len(users_df)} records")
    print(f"Posts: {len(posts_df)} records")  
    print(f"Interactions: {len(interactions_df)} records")
    print("\nFiles generated in 'data/' directory")
    print("Data collection complete!")

if __name__ == "__main__":
    main()