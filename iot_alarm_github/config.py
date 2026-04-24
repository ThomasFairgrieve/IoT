"""
Configuration Settings for IoT Alarm System
IMPORTANT: Replace these values with your own details before running!
"""

# ==================== EMAIL SETTINGS ====================
# Gmail settings - You need to use an App Password, not your regular password
# To get App Password: Google Account > Security > 2-Step Verification > App passwords
EMAIL_ADDRESS = "your_email@gmail.com"          # TODO: Replace with your Gmail address
EMAIL_PASSWORD = "your_app_password_here"       # TODO: Replace with Gmail App Password
ALERT_RECIPIENT = "recipient@gmail.com"         # TODO: Replace with who should receive alerts

# SMTP Server settings (these are correct for Gmail - don't change)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

# ==================== MQTT SETTINGS ====================
# Using free public test broker (no login needed)
MQTT_BROKER = "test.mosquitto.org"  
MQTT_PORT = 1883
MQTT_TOPIC = "home/alarm/motion"
MQTT_CLIENT_ID = "alarm_sensor_001"

# ==================== DATABASE SETTINGS ====================
DATABASE_NAME = "alarm_log.db"

# ==================== SYSTEM SETTINGS ====================
SYSTEM_NAME = "Home Security System"
LOCATION = "Living Room"

# Sensor simulation settings
MOTION_CHECK_INTERVAL = 5  # Seconds between sensor checks
MOTION_PROBABILITY = 0.3   # 30% chance of detecting motion (for simulation)
