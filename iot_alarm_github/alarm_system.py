"""
IoT Burglar Alarm System - Main Application
Simulates PIR sensor, sends email alerts, logs to database, and publishes MQTT messages
"""

import sqlite3
import smtplib
import time
import random
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import paho.mqtt.client as mqtt
import json
import config  # Import our configuration

# ==================== DATABASE FUNCTIONS ====================

def setup_database():
    """Create the database and table if they don't exist"""
    conn = sqlite3.connect(config.DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS motion_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            location TEXT NOT NULL,
            alert_sent BOOLEAN NOT NULL,
            temperature REAL,
            notes TEXT
        )
    ''')
    
    conn.commit()
    conn.close()
    print(f"✓ Database '{config.DATABASE_NAME}' ready")


def log_motion_event(location, alert_sent, temperature=None, notes=""):
    """Log a motion detection event to the database"""
    conn = sqlite3.connect(config.DATABASE_NAME)
    cursor = conn.cursor()
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute('''
        INSERT INTO motion_events (timestamp, location, alert_sent, temperature, notes)
        VALUES (?, ?, ?, ?, ?)
    ''', (timestamp, location, alert_sent, temperature, notes))
    
    conn.commit()
    event_id = cursor.lastrowid
    conn.close()
    
    print(f"✓ Motion event logged to database (ID: {event_id})")
    return event_id


# ==================== EMAIL FUNCTIONS ====================

def send_email_alert(location, timestamp):
    """Send an email alert when motion is detected"""
    try:
        # Create email message
        msg = MIMEMultipart()
        msg['From'] = config.EMAIL_ADDRESS
        msg['To'] = config.ALERT_RECIPIENT
        msg['Subject'] = f"🚨 INTRUDER ALERT - {config.SYSTEM_NAME}"
        
        # Email body
        body = f"""
        MOTION DETECTED!
        
        System: {config.SYSTEM_NAME}
        Location: {location}
        Time: {timestamp}
        
        Please check your security system immediately.
        
        This is an automated message from your IoT Alarm System.
        """
        
        msg.attach(MIMEText(body, 'plain'))
        
        # Connect to Gmail's SMTP server and send
        server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
        server.starttls()  # Secure the connection
        server.login(config.EMAIL_ADDRESS, config.EMAIL_PASSWORD)
        
        text = msg.as_string()
        server.sendmail(config.EMAIL_ADDRESS, config.ALERT_RECIPIENT, text)
        server.quit()
        
        print(f"✓ Email alert sent to {config.ALERT_RECIPIENT}")
        return True
        
    except Exception as e:
        print(f"✗ Email failed: {e}")
        return False


# ==================== MQTT FUNCTIONS ====================

def setup_mqtt():
    """Set up MQTT client for M2M communication"""
    client = mqtt.Client(client_id=config.MQTT_CLIENT_ID)
    
    # Set up callbacks
    client.on_connect = on_mqtt_connect
    client.on_publish = on_mqtt_publish
    
    try:
        client.connect(config.MQTT_BROKER, config.MQTT_PORT, 60)
        client.loop_start()  # Start network loop in background
        print(f"✓ Connected to MQTT broker: {config.MQTT_BROKER}")
        return client
    except Exception as e:
        print(f"✗ MQTT connection failed: {e}")
        return None


def on_mqtt_connect(client, userdata, flags, rc):
    """Callback when MQTT connection is established"""
    if rc == 0:
        print("✓ MQTT connected successfully")
    else:
        print(f"✗ MQTT connection failed with code {rc}")


def on_mqtt_publish(client, userdata, mid):
    """Callback when MQTT message is published"""
    print(f"✓ MQTT message published (ID: {mid})")


def publish_motion_event(mqtt_client, location, timestamp):
    """Publish motion event to MQTT broker"""
    if mqtt_client is None:
        print("✗ No MQTT client available")
        return False
    
    try:
        # Create JSON message
        message = {
            "system": config.SYSTEM_NAME,
            "location": location,
            "timestamp": timestamp,
            "event_type": "motion_detected",
            "severity": "high"
        }
        
        # Publish to MQTT topic
        result = mqtt_client.publish(
            config.MQTT_TOPIC, 
            json.dumps(message),
            qos=1  # Quality of Service level 1 (at least once delivery)
        )
        
        if result.rc == mqtt.MQTT_ERR_SUCCESS:
            print(f"✓ MQTT message queued for topic: {config.MQTT_TOPIC}")
            return True
        else:
            print(f"✗ MQTT publish failed with code: {result.rc}")
            return False
            
    except Exception as e:
        print(f"✗ MQTT publish error: {e}")
        return False


# ==================== SENSOR SIMULATION ====================

def simulate_pir_sensor():
    """
    Simulate a PIR (Passive Infrared) motion sensor
    Returns True if motion detected, False otherwise
    
    In real hardware, this would read from GPIO pins
    For simulation, we use random probability
    """
    return random.random() < config.MOTION_PROBABILITY


def get_simulated_temperature():
    """Simulate a temperature reading (in Celsius)"""
    # Random temperature between 18-24°C
    return round(random.uniform(18.0, 24.0), 1)


# ==================== MAIN SYSTEM ====================

def main():
    """Main alarm system loop"""
    print("\n" + "="*50)
    print(f"   {config.SYSTEM_NAME}")
    print("   IoT Burglar Alarm - Assignment 2")
    print("="*50 + "\n")
    
    # Initialize database
    print("Initializing system...")
    setup_database()
    
    # Connect to MQTT broker
    mqtt_client = setup_mqtt()
    
    print(f"\nMonitoring location: {config.LOCATION}")
    print(f"Checking every {config.MOTION_CHECK_INTERVAL} seconds")
    print("Press Ctrl+C to stop\n")
    print("-"*50 + "\n")
    
    try:
        while True:
            # Check sensor
            motion_detected = simulate_pir_sensor()
            
            if motion_detected:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                temperature = get_simulated_temperature()
                
                print(f"\n🚨 MOTION DETECTED at {timestamp}")
                print(f"   Location: {config.LOCATION}")
                print(f"   Temperature: {temperature}°C")
                
                # Send email alert
                email_sent = send_email_alert(config.LOCATION, timestamp)
                
                # Publish to MQTT
                mqtt_sent = publish_motion_event(mqtt_client, config.LOCATION, timestamp)
                
                # Log to database
                notes = "Alert triggered"
                if email_sent:
                    notes += " - Email sent"
                if mqtt_sent:
                    notes += " - MQTT published"
                    
                log_motion_event(
                    location=config.LOCATION,
                    alert_sent=email_sent,
                    temperature=temperature,
                    notes=notes
                )
                
                print("-"*50 + "\n")
            else:
                # No motion - just a status message every 10 checks
                if random.random() < 0.1:
                    print("✓ System active - no motion detected")
            
            # Wait before next check
            time.sleep(config.MOTION_CHECK_INTERVAL)
            
    except KeyboardInterrupt:
        print("\n\nShutting down alarm system...")
        if mqtt_client:
            mqtt_client.loop_stop()
            mqtt_client.disconnect()
        print("✓ System stopped\n")


if __name__ == "__main__":
    main()
