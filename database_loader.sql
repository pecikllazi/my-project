-- Social Media Analytics System Database Schema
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

-- Views for common queries
-- Top performing posts view
CREATE VIEW top_performing_posts AS
SELECT 
    p.post_id,
    p.user_id,
    u.username,
    p.platform,
    p.content_type,
    p.total_engagement,
    p.engagement_category,
    p.post_date
FROM posts p
JOIN users u ON p.user_id = u.user_id
WHERE p.total_engagement > (
    SELECT AVG(total_engagement) * 1.5 FROM posts
)
ORDER BY p.total_engagement DESC;

-- User activity summary view
CREATE VIEW user_activity_summary AS
SELECT 
    u.user_id,
    u.username,
    u.age_group,
    u.followers_count,
    COUNT(p.post_id) as total_posts,
    AVG(p.total_engagement) as avg_engagement,
    COUNT(i.interaction_id) as total_interactions
FROM users u
LEFT JOIN posts p ON u.user_id = p.user_id
LEFT JOIN interactions i ON u.user_id = i.user_id
GROUP BY u.user_id, u.username, u.age_group, u.followers_count;

-- Platform engagement trends view
CREATE VIEW platform_engagement_trends AS
SELECT 
    platform,
    DATE(post_date) as post_date,
    COUNT(*) as posts_count,
    AVG(total_engagement) as avg_engagement,
    SUM(total_engagement) as total_engagement
FROM posts
GROUP BY platform, DATE(post_date)
ORDER BY post_date DESC, total_engagement DESC;

-- Hourly activity patterns view
CREATE VIEW hourly_activity_patterns AS
SELECT 
    hour,
    COUNT(*) as total_interactions,
    COUNT(DISTINCT user_id) as unique_users,
    AVG(CASE WHEN interaction_type = 'like' THEN 1 ELSE 0 END) * 100 as like_percentage
FROM interactions
GROUP BY hour
ORDER BY hour;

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

-- Create indexes for better query performance
CREATE INDEX idx_posts_engagement ON posts(total_engagement DESC);
CREATE INDEX idx_posts_platform_date ON posts(platform, post_date);
CREATE INDEX idx_interactions_time_type ON interactions(interaction_time, interaction_type);
CREATE INDEX idx_users_engagement ON users(followers_count DESC);

-- Sample queries for testing
-- Top 10 most engaging posts
-- SELECT * FROM top_performing_posts LIMIT 10;

-- Platform comparison
-- SELECT platform, AVG(total_engagement) as avg_engagement 
-- FROM posts GROUP BY platform ORDER BY avg_engagement DESC;

-- User engagement distribution
-- SELECT age_group, AVG(total_interactions) as avg_interactions 
-- FROM user_activity_summary GROUP BY age_group;

-- Peak activity hours
-- SELECT * FROM hourly_activity_patterns ORDER BY total_interactions DESC LIMIT 5;

COMMIT;