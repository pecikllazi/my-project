# Social Media Analytics System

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