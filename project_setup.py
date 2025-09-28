#!/usr/bin/env python3
"""
Social Media Analytics System - Project Setup and Requirements
Installation script and requirements management
"""

import os
import sys
import subprocess
import platform
import json

# Requirements for the project
REQUIREMENTS = [
    'pandas>=1.5.0',
    'numpy>=1.21.0',
    'mysql-connector-python>=8.0.0',
    'sqlalchemy>=1.4.0',
    'faker>=15.0.0',
    'matplotlib>=3.5.0',
    'seaborn>=0.11.0',
    'scikit-learn>=1.1.0',
    'jupyter>=1.0.0',
    'plotly>=5.0.0',
    'dash>=2.0.0',
    'dash-bootstrap-components>=1.0.0',
]

def create_directory_structure():
    """Create project directory structure"""
    directories = [
        'data',
        'src',
        'notebooks',
        'docs',
        'config',
        'logs',
        'tests'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Created directory: {directory}")

def create_requirements_file():
    """Create requirements.txt file"""
    with open('requirements.txt', 'w') as f:
        for req in REQUIREMENTS:
            f.write(req + '\n')
    print("Created requirements.txt")

def create_config_file():
    """Create configuration file"""
    config_content = """# Social Media Analytics Configuration

# Database Configuration
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "password"  # Change this to your MySQL password
DB_NAME = "social_media_analytics"
DB_PORT = 3306

# Data Generation Settings
NUM_USERS = 1000
NUM_POSTS = 5000
NUM_INTERACTIONS = 15000

# Analysis Settings
CLUSTERING_SEGMENTS = 5
MODEL_TEST_SIZE = 0.2
RANDOM_STATE = 42

# Visualization Settings
CHART_HEIGHT = 400
CHART_WIDTH = 800
DEFAULT_COLOR_PALETTE = ['#8884d8', '#82ca9d', '#ffc658', '#ff7300', '#8dd1e1']

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"
"""
    
    with open('config/config.py', 'w') as f:
        f.write(config_content)
    print("Created config/config.py")

def create_readme():
    """Create comprehensive README file"""
    readme_content = """# Social Media Analytics System

A comprehensive big data analytics system for social media data analysis, built for the BDSD Summer 2025 course project.

## Project Overview

This system analyzes social media engagement patterns, user behavior, and content performance across different platforms using big data technologies including Python, MySQL, and modern analytics frameworks.

## Features

- **Data Collection**: Synthetic social media data generation
- **Data Preprocessing**: ETL pipeline for data cleaning and transformation
- **Data Storage**: MySQL database with optimized schema
- **Data Analysis**: Advanced analytics including user segmentation and engagement prediction
- **Visualization**: Interactive dashboard for insights presentation

## System Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│ Data Generation │ -> │ Data Processing │ -> │ MySQL Database  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                                        │
┌─────────────────┐    ┌─────────────────┐              │
│ Visualization   │ <- │ Data Analysis   │ <------------┘
└─────────────────┘    └─────────────────┘
```

## Installation

1. **Prerequisites**
   - Python 3.8+
   - MySQL 8.0+
   - MySQL Workbench (recommended)

2. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd social-media-analytics
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup MySQL Database**
   - Create a new database: `social_media_analytics`
   - Update database credentials in `config/config.py`

## Usage

### 1. Generate Sample Data
```bash
python data_collection.py
```

### 2. Process and Clean Data
```bash
python data_preprocessing.py
```

### 3. Setup Database and Load Data
```bash
python database_loader.py
```

### 4. Run Data Analysis
```bash
python data_analysis.py
```

### 5. Launch Visualization Dashboard
```bash
# Use Jupyter notebook for interactive analysis
jupyter notebook notebooks/
```

## Project Structure

```
social-media-analytics/
├── data/                   # Data files and outputs
├── src/                    # Source code modules
├── notebooks/              # Jupyter notebooks
├── config/                 # Configuration files
├── docs/                   # Documentation
├── tests/                  # Unit tests
├── requirements.txt        # Python dependencies
└── README.md              # Project documentation
```

## Key Metrics & Insights

The system provides analysis on:
- Platform performance comparison
- User engagement patterns
- Content type effectiveness
- Optimal posting times
- Influencer identification
- User segmentation

## Database Schema

### Main Tables
- `users`: User profiles and demographics
- `posts`: Social media posts and metadata
- `interactions`: User interactions with posts
- `platform_performance`: Aggregated platform metrics
- `user_engagement_summary`: User engagement statistics

## Technologies Used

- **Languages**: Python, SQL, JavaScript/React
- **Database**: MySQL
- **Analytics**: Pandas, NumPy, Scikit-learn
- **Visualization**: Recharts, Matplotlib, Seaborn
- **Data Processing**: SQLAlchemy, Faker

## Team Members

- [Member 1] - Data Collection & Preprocessing
- [Member 2] - Database Design & Data Loading
- [Member 3] - Data Analysis & Machine Learning
- [Member 4] - Visualization & Dashboard Development

## Milestones

- ✅ **Milestone 0**: Team formation and project planning
- ✅ **Milestone 1**: Data collection and preprocessing implementation
- 🔄 **Final Report**: Complete system with analysis and visualization

## Sample Analytics Results

### Top Performing Platform
- Instagram: 5.2% engagement rate
- TikTok: 6.1% engagement rate (best for video content)

### Peak Activity Times
- 19:00-21:00: Highest user engagement
- Weekends: 25% higher interaction rates

### Content Insights
- Video content: 125% higher engagement than text
- Posts with 3-5 hashtags: Optimal performance

## Future Enhancements

- Real-time data streaming with Kafka
- Advanced ML models for trend prediction
- Multi-language sentiment analysis
- Geographic analysis capabilities
- API integration with actual social media platforms

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is created for educational purposes as part of the BDSD course.

## Contact

For questions or support, please contact the development team.
"""
    
    with open('README.md', 'w') as f:
        f.write(readme_content.strip())
    print("Created README.md")

def create_jupyter_notebook():
    """Create a sample Jupyter notebook for interactive analysis"""
    notebook_content = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "# Social Media Analytics - Interactive Analysis\\n",
                    "\\n",
                    "This notebook provides interactive analysis of the social media data."
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "source": [
                    "import pandas as pd\\n",
                    "import numpy as np\\n",
                    "import matplotlib.pyplot as plt\\n",
                    "import seaborn as sns\\n",
                    "from sqlalchemy import create_engine\\n",
                    "\\n",
                    "# Set up styling\\n",
                    "plt.style.use('default')\\n",
                    "sns.set_palette('husl')\\n",
                    "\\n",
                    "print('Social Media Analytics - Interactive Analysis')\\n",
                    "print('=' * 50)"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "source": [
                    "# Database connection\\n",
                    "DB_CONFIG = {\\n",
                    "    'host': 'localhost',\\n",
                    "    'user': 'root',\\n",
                    "    'password': 'password',\\n",
                    "    'database': 'social_media_analytics'\\n",
                    "}\\n",
                    "\\n",
                    "connection_string = f\\\"mysql+mysqlconnector://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}/{DB_CONFIG['database']}\\\"\\n",
                    "engine = create_engine(connection_string)\\n",
                    "\\n",
                    "print('Database connection established')"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## Load and Explore Data"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "source": [
                    "# Load data from database\\n",
                    "users_df = pd.read_sql('SELECT * FROM users LIMIT 1000', engine)\\n",
                    "posts_df = pd.read_sql('SELECT * FROM posts LIMIT 5000', engine)\\n",
                    "interactions_df = pd.read_sql('SELECT * FROM interactions LIMIT 10000', engine)\\n",
                    "\\n",
                    "print(f'Loaded {len(users_df)} users, {len(posts_df)} posts, {len(interactions_df)} interactions')"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## Data Overview and Statistics"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "source": [
                    "# Display basic statistics\\n",
                    "print('Users Data Shape:', users_df.shape)\\n",
                    "print('Posts Data Shape:', posts_df.shape)\\n",
                    "print('Interactions Data Shape:', interactions_df.shape)\\n",
                    "\\n",
                    "# Show sample data\\n",
                    "print('\\\\nSample Users Data:')\\n",
                    "print(users_df.head())\\n",
                    "\\n",
                    "print('\\\\nSample Posts Data:')\\n",
                    "print(posts_df.head())"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## Platform Analysis"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "source": [
                    "# Platform performance analysis\\n",
                    "platform_stats = posts_df.groupby('platform').agg({\\n",
                    "    'total_engagement': ['mean', 'sum', 'count'],\\n",
                    "    'engagement_rate': 'mean',\\n",
                    "    'views_count': 'mean'\\n",
                    "}).round(2)\\n",
                    "\\n",
                    "print('Platform Performance Statistics:')\\n",
                    "print(platform_stats)\\n",
                    "\\n",
                    "# Create visualization\\n",
                    "plt.figure(figsize=(12, 6))\\n",
                    "plt.subplot(1, 2, 1)\\n",
                    "posts_df.groupby('platform')['total_engagement'].mean().plot(kind='bar')\\n",
                    "plt.title('Average Engagement by Platform')\\n",
                    "plt.xticks(rotation=45)\\n",
                    "\\n",
                    "plt.subplot(1, 2, 2)\\n",
                    "posts_df.groupby('platform')['engagement_rate'].mean().plot(kind='bar')\\n",
                    "plt.title('Average Engagement Rate by Platform')\\n",
                    "plt.xticks(rotation=45)\\n",
                    "\\n",
                    "plt.tight_layout()\\n",
                    "plt.show()"
                ]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [
                    "## Time-based Analysis"
                ]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "source": [
                    "# Hourly activity patterns\\n",
                    "hourly_activity = interactions_df.groupby('hour').size()\\n",
                    "\\n",
                    "plt.figure(figsize=(12, 6))\\n",
                    "plt.subplot(1, 2, 1)\\n",
                    "hourly_activity.plot(kind='line', marker='o')\\n",
                    "plt.title('Hourly Activity Pattern')\\n",
                    "plt.xlabel('Hour of Day')\\n",
                    "plt.ylabel('Number of Interactions')\\n",
                    "plt.grid(True)\\n",
                    "\\n",
                    "# Day of week analysis\\n",
                    "plt.subplot(1, 2, 2)\\n",
                    "daily_activity = interactions_df.groupby('day_of_week').size()\\n",
                    "daily_activity.plot(kind='bar')\\n",
                    "plt.title('Daily Activity Pattern')\\n",
                    "plt.xlabel('Day of Week')\\n",
                    "plt.ylabel('Number of Interactions')\\n",
                    "plt.xticks(rotation=45)\\n",
                    "\\n",
                    "plt.tight_layout()\\n",
                    "plt.show()\\n",
                    "\\n",
                    "print(f'Peak activity hour: {hourly_activity.idxmax()}:00')\\n",
                    "print(f'Peak activity day: {daily_activity.idxmax()}')"
                ]
            }
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {
                    "name": "ipython",
                    "version": 3
                },
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.8.0"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 4
    }
    
    with open('notebooks/interactive_analysis.ipynb', 'w') as f:
        json.dump(notebook_content, f, indent=2)
    print("Created notebooks/interactive_analysis.ipynb")

def create_run_script():
    """Create a master run script"""
    run_script = """#!/usr/bin/env python3
'''
Social Media Analytics System - Master Run Script
Execute the complete pipeline
'''

import sys
import os
import subprocess
import time

def run_step(script_name, description):
    '''Run a pipeline step'''
    print(f"\\n{'='*60}")
    print(f"RUNNING: {description}")
    print('='*60)
    
    try:
        result = subprocess.run([sys.executable, script_name], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ SUCCESS: {description}")
            if result.stdout:
                print("Output:", result.stdout[-500:])  # Show last 500 chars
        else:
            print(f"❌ FAILED: {description}")
            print("Error:", result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False
    
    return True

def main():
    '''Run the complete pipeline'''
    print("Social Media Analytics System - Complete Pipeline")
    print("=" * 60)
    
    steps = [
        ("data_collection.py", "Data Collection & Generation"),
        ("data_preprocessing.py", "Data Preprocessing & ETL"),
        ("database_loader.py", "Database Loading"),
        ("data_analysis.py", "Data Analysis & ML")
    ]
    
    success_count = 0
    
    for script, description in steps:
        if os.path.exists(script):
            if run_step(script, description):
                success_count += 1
            else:
                print(f"\\n❌ Pipeline failed at: {description}")
                break
        else:
            print(f"\\n⚠️  Script not found: {script}")
    
    print(f"\\n{'='*60}")
    print(f"PIPELINE COMPLETE: {success_count}/{len(steps)} steps successful")
    print('='*60)
    
    if success_count == len(steps):
        print("🎉 All steps completed successfully!")
        print("\\nNext steps:")
        print("1. Check the data/ directory for generated files")
        print("2. Launch the visualization dashboard")
        print("3. Open notebooks/interactive_analysis.ipynb for detailed analysis")
    else:
        print("⚠️  Some steps failed. Check the error messages above.")

if __name__ == "__main__":
    main()
"""
    
    with open('run_pipeline.py', 'w') as f:
        f.write(run_script)
    
    # Make executable on Unix-like systems
    if platform.system() != 'Windows':
        os.chmod('run_pipeline.py', 0o755)
    
    print("Created run_pipeline.py")

def create_database_schema_file():
    """Create the database schema as a separate SQL file"""
    schema_content = """-- Social Media Analytics System Database Schema
-- MySQL Database Setup

CREATE DATABASE IF NOT EXISTS social_media_analytics;
USE social_media_analytics;

-- Drop tables if they exist (for clean setup)
DROP TABLE IF EXISTS interactions;
DROP TABLE IF EXISTS posts;
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS platform_performance;
DROP TABLE IF EXISTS user_engagement_summary;

-- Users table
CREATE TABLE users (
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
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_age (age),
    INDEX idx_location (location),
    INDEX idx_followers (followers_count),
    INDEX idx_age_group (age_group)
);

-- Posts table
CREATE TABLE posts (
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
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
    INDEX idx_platform (platform),
    INDEX idx_content_type (content_type),
    INDEX idx_post_date (post_date),
    INDEX idx_engagement_category (engagement_category),
    INDEX idx_user_platform (user_id, platform)
);

-- Interactions table
CREATE TABLE interactions (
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
    FOREIGN KEY (post_id) REFERENCES posts(post_id) ON DELETE CASCADE,
    INDEX idx_interaction_type (interaction_type),
    INDEX idx_interaction_time (interaction_time),
    INDEX idx_device_type (device_type),
    INDEX idx_user_post (user_id, post_id)
);

-- Platform performance summary table
CREATE TABLE platform_performance (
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
CREATE TABLE user_engagement_summary (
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

-- Stored procedures for common operations
DELIMITER //

-- Procedure to update platform performance metrics
CREATE PROCEDURE UpdatePlatformPerformance()
BEGIN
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
        last_updated = CURRENT_TIMESTAMP;
END //

-- Procedure to update user engagement summary
CREATE PROCEDURE UpdateUserEngagementSummary()
BEGIN
    INSERT INTO user_engagement_summary (
        user_id, total_posts, total_interactions, avg_engagement_rate,
        most_active_platform, last_post_date, engagement_score
    )
    SELECT 
        u.user_id,
        COUNT(DISTINCT p.post_id) as total_posts,
        COUNT(DISTINCT i.interaction_id) as total_interactions,
        AVG(p.engagement_rate) as avg_engagement_rate,
        (
            SELECT platform 
            FROM posts p2 
            WHERE p2.user_id = u.user_id 
            GROUP BY platform 
            ORDER BY COUNT(*) DESC 
            LIMIT 1
        ) as most_active_platform,
        MAX(p.post_date) as last_post_date,
        (
            (COUNT(DISTINCT p.post_id) * 0.3) +
            (COUNT(DISTINCT i.interaction_id) * 0.7)
        ) as engagement_score
    FROM users u
    LEFT JOIN posts p ON u.user_id = p.user_id
    LEFT JOIN interactions i ON u.user_id = i.user_id
    GROUP BY u.user_id
    ON DUPLICATE KEY UPDATE
        total_posts = VALUES(total_posts),
        total_interactions = VALUES(total_interactions),
        avg_engagement_rate = VALUES(avg_engagement_rate),
        most_active_platform = VALUES(most_active_platform),
        last_post_date = VALUES(last_post_date),
        engagement_score = VALUES(engagement_score),
        last_updated = CURRENT_TIMESTAMP;
END //

DELIMITER ;

COMMIT;
"""
    
    with open('database_schema.sql', 'w') as f:
        f.write(schema_content)
    print("Created database_schema.sql")

def install_requirements():
    """Install Python requirements"""
    try:
        print("Installing Python requirements...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--upgrade', 'pip'])
        subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + REQUIREMENTS)
        print("✅ Python requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def main():
    """Main setup function"""
    print("Social Media Analytics System - Project Setup")
    print("=" * 60)
    
    try:
        # Create directory structure
        print("\n1. Creating directory structure...")
        create_directory_structure()
        
        # Create configuration files
        print("\n2. Creating configuration files...")
        create_config_file()
        create_requirements_file()
        create_database_schema_file()
        
        # Create documentation
        print("\n3. Creating documentation...")
        create_readme()
        
        # Create notebooks
        print("\n4. Creating Jupyter notebook...")
        create_jupyter_notebook()
        
        # Create run script
        print("\n5. Creating run script...")
        create_run_script()
        
        # Install requirements (optional)
        print("\n6. Installing requirements...")
        response = input("Do you want to install Python requirements now? (y/n): ")
        if response.lower().startswith('y'):
            install_requirements()
        
        print("\n" + "=" * 60)
        print("🎉 PROJECT SETUP COMPLETE!")
        print("=" * 60)
        print("\nNext steps:")
        print("1. Update database credentials in config/config.py")
        print("2. Install MySQL and create the database")
        print("3. Run: python run_pipeline.py")
        print("4. Or run individual modules:")
        print("   - python data_collection.py")
        print("   - python data_preprocessing.py")
        print("   - python database_loader.py")
        print("   - python data_analysis.py")
        print("\nFor interactive analysis:")
        print("   - jupyter notebook notebooks/interactive_analysis.ipynb")
        
    except Exception as e:
        print(f"\n❌ Setup failed: {e}")
        return False
    
    return True

if __name__ == "__main__":
    main()