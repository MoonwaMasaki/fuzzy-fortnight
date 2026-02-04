# Import necessary modules
from datetime import datetime
import time
import os
import sys
import platform

# Detect operating system and set up audio
SYSTEM = platform.system()

# Try to import platform-specific audio modules
if SYSTEM == "Windows":
    try:
        import winsound
        AUDIO_METHOD = "winsound"
    except ImportError:
        AUDIO_METHOD = "beep"
else:  # Linux, Mac, etc.
    AUDIO_METHOD = "system"

# Get alarm time from user
alarm_time = input("Enter the alarm time in HH:MM or HH:MM AM/PM format: ")

# Parse the alarm time
try:
    # Check if AM/PM format is provided
    if 'AM' in alarm_time.upper() or 'PM' in alarm_time.upper():
        # Extract hours, minutes, and period
        time_part = alarm_time.split()[0]  # Get HH:MM part
        alarm_hour = time_part.split(':')[0].zfill(2)  # Ensure 2 digits
        alarm_minute = time_part.split(':')[1]
        alarm_period = alarm_time.split()[1].upper()  # Get AM/PM
    else:
        # 24-hour format
        alarm_hour = alarm_time.split(':')[0].zfill(2)
        alarm_minute = alarm_time.split(':')[1]
        alarm_period = None
    
    print(f"Setting alarm for {alarm_hour}:{alarm_minute}" + (f" {alarm_period}" if alarm_period else ""))
    
except (IndexError, ValueError):
    print("Invalid time format. Please use HH:MM or HH:MM AM/PM")
    exit()

# Function to play alarm sound
def play_alarm():
    """Play alarm sound using available method"""
    print("🔔 ALARM! WAKE UP! 🔔")
    
    if AUDIO_METHOD == "winsound":
        # Windows - use winsound
        try:
            # Check if custom sound file exists
            if os.path.exists('alarm_sound.wav'):
                winsound.PlaySound('alarm_sound.wav', winsound.SND_FILENAME)
            else:
                # Play system beep sound multiple times
                for _ in range(5):
                    winsound.Beep(1000, 500)  # 1000 Hz for 500ms
                    time.sleep(0.1)
        except Exception as e:
            print(f"Error playing sound: {e}")
            # Fallback to print beep
            for _ in range(5):
                print('\a')
                time.sleep(0.5)
    
    elif AUDIO_METHOD == "system":
        # Linux/Mac - try different audio commands
        alarm_played = False
        
        # Check if custom sound file exists
        if os.path.exists('alarm_sound.mp3'):
            # Try common Linux/Mac audio players
            for player in ['afplay', 'mpg123', 'ffplay', 'cvlc']:  # afplay=Mac, others=Linux
                try:
                    result = os.system(f'which {player} > /dev/null 2>&1')
                    if result == 0:  # Command exists
                        os.system(f'{player} alarm_sound.mp3 > /dev/null 2>&1 &')
                        alarm_played = True
                        break
                except:
                    continue
        
        # If no MP3 player found or no file, use system beep
        if not alarm_played:
            for _ in range(10):
                print('\a')  # System beep
                sys.stdout.flush()
                time.sleep(0.3)
    
    else:
        # Fallback - just use print beep
        for _ in range(10):
            print('\a')
            sys.stdout.flush()
            time.sleep(0.3)

# Main alarm loop
while True:
    now = datetime.now()
    
    if alarm_period:
        # 12-hour format comparison
        current_hour = now.strftime("%I")  # 12-hour format with leading zero
        current_minute = now.strftime("%M")
        current_period = now.strftime("%p")
        
        if (alarm_hour == current_hour and
            alarm_minute == current_minute and
            alarm_period == current_period):
            print(f"Wake Up! It's {alarm_hour}:{alarm_minute} {alarm_period}")
            play_alarm()
            break
    else:
        # 24-hour format comparison
        current_hour = now.strftime("%H")  # 24-hour format
        current_minute = now.strftime("%M")
        
        if alarm_hour == current_hour and alarm_minute == current_minute:
            print(f"Wake Up! It's {alarm_hour}:{alarm_minute}")
            play_alarm()
            break
    
    # Sleep for a short time to avoid excessive CPU usage
    time.sleep(1)
