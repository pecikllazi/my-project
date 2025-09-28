# Social Media Analytics Configuration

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
