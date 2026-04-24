# IoT Burglar Alarm System

Complete IoT alarm system with sensor simulation, email alerts, database logging, and MQTT messaging for Assignment 2.

## Features

✅ **Sensor Simulation** - Simulates PIR motion sensor  
✅ **Email Alerts** - Sends notifications when motion detected (SMTP)  
✅ **Database Logging** - Stores all events in SQLite database  
✅ **MQTT Messaging** - Publishes events to MQTT broker (M2M communication)

## What's Included

```
iot-alarm-system/
├── alarm_system.py      # Main alarm code
├── config.py            # Configuration settings
├── requirements.txt     # Python packages needed
├── .gitignore          # Git ignore file
└── README.md           # This file
```

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/iot-alarm-system
cd iot-alarm-system
```

### 2. Install Python Packages

```bash
pip install -r requirements.txt
```

This installs:
- `paho-mqtt` - MQTT client library for M2M communication

### 3. Configure Email Settings

**IMPORTANT:** Edit `config.py` before running!

```python
EMAIL_ADDRESS = "your_email@gmail.com"          # Your Gmail
EMAIL_PASSWORD = "your_app_password_here"       # Gmail App Password
ALERT_RECIPIENT = "recipient@gmail.com"         # Who gets alerts
```

#### Getting Gmail App Password:

1. Go to [Google Account](https://myaccount.google.com/) → Security
2. Enable **2-Step Verification** (required)
3. Search for "App passwords"
4. Generate password for "Mail"
5. Copy the 16-character password into `config.py`

**Note:** You must use an App Password, not your regular Gmail password!

### 4. Run the Alarm System

```bash
python alarm_system.py
```

Press `Ctrl+C` to stop.

## How It Works

### The IoT Cycle

```
SENSE → CONNECT → PROCESS → ACT
```

1. **SENSE**: PIR sensor simulated (random motion detection every 5 seconds)
2. **CONNECT**: Data sent via SMTP (email) and MQTT (M2M)
3. **PROCESS**: System decides to trigger alert based on sensor input
4. **ACT**: Email sent, database updated, MQTT message published

### When Motion is Detected:

✉️ **Email sent** to alert recipient  
💾 **Event logged** to SQLite database (`alarm_log.db`)  
📡 **MQTT message published** to broker for M2M communication  
📊 **Data recorded** with timestamp, location, and temperature

### M2M Communication (MQTT)

- Alarm system **publishes** motion events to MQTT broker
- Other devices can **subscribe** to receive these events in real-time
- Demonstrates device-to-device communication
- Topic: `home/alarm/motion`
- Public broker: `test.mosquitto.org`

You can monitor MQTT messages at: http://www.hivemq.com/demos/websocket-client/
- Connect to `test.mosquitto.org` port `8000`
- Subscribe to `home/alarm/motion`

### Database Schema

```sql
CREATE TABLE motion_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    location TEXT NOT NULL,
    alert_sent BOOLEAN NOT NULL,
    temperature REAL,
    notes TEXT
);
```

## Customising Settings

In `config.py`, you can change:

```python
MOTION_CHECK_INTERVAL = 5      # Seconds between sensor checks
MOTION_PROBABILITY = 0.3       # 30% chance of motion (for simulation)
LOCATION = "Living Room"       # Where sensor is located
SYSTEM_NAME = "Home Security"  # Your system name
```

## Troubleshooting

### Email Not Sending

**Problem**: `SMTPAuthenticationError`

**Solutions**:
- Use an App Password, NOT your regular Gmail password
- Enable 2-Step Verification in Google Account first
- Double-check `EMAIL_ADDRESS` and `EMAIL_PASSWORD` in `config.py`
- Check spelling and remove any extra spaces

### MQTT Connection Failed

**Problem**: `Connection refused` or timeout

**Solutions**:
- Check your internet connection
- The public broker `test.mosquitto.org` might be temporarily down
- Try again in a few minutes
- MQTT is optional - the system still works without it

### Module Not Found

**Problem**: `ModuleNotFoundError: No module named 'paho'`

**Solution**:
```bash
pip install -r requirements.txt
```

## Assignment 2 Requirements Covered

This code demonstrates:

✅ **Email alerts** - SMTP implementation for homeowner notification  
✅ **Database for device data** - SQLite logging of all motion events  
✅ **Connected and normalised M2M operations** - MQTT messaging  
✅ **Programming techniques** - Functions, error handling, modular code  
✅ **Device management** - Sensor simulation and system control  
✅ **Processing and action management** - Event-driven alert system

## Understanding the Code

All code is heavily commented. Key sections to study:

**alarm_system.py:**
- `setup_database()` - Creates SQLite database
- `send_email_alert()` - SMTP email functionality
- `setup_mqtt()` - Connects to MQTT broker
- `publish_motion_event()` - M2M communication
- `simulate_pir_sensor()` - Sensor simulation
- `main()` - Main program loop

**config.py:**
- All system settings in one place
- Easy to modify for testing

## Next Steps

1. ✅ Run the system and verify it works
2. 📸 Take screenshots for your portfolio
3. 📝 Document how each component works
4. 🔧 Customise settings and test different scenarios
5. 🤖 Adapt for Raspberry Pi with real GPIO sensors

## Adapting for Raspberry Pi

To use a real PIR sensor on Raspberry Pi, replace the `simulate_pir_sensor()` function with GPIO code:

```python
import RPi.GPIO as GPIO

PIR_PIN = 17  # GPIO pin number

GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_PIN, GPIO.IN)

def read_pir_sensor():
    """Read real PIR sensor from GPIO"""
    return GPIO.input(PIR_PIN) == GPIO.HIGH
```

## License

Educational use for BTEC Assignment 2.

## Support

For issues or questions:
1. Read the troubleshooting section above
2. Check all settings in `config.py`
3. Make sure packages are installed: `pip install -r requirements.txt`
