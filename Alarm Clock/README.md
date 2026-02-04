# Python Alarm Clock

A simple, cross-platform command-line alarm clock application built with Python that alerts you at your specified time.

## Description

This alarm clock works on Windows, Mac, and Linux without requiring any external packages. It uses built-in system audio capabilities to alert you when your alarm time arrives. Supports both 12-hour (AM/PM) and 24-hour time formats.

## Features

- **No external dependencies required** - works out of the box on all platforms
- Set alarms using 12-hour format (HH:MM AM/PM) or 24-hour format (HH:MM)
- Cross-platform support (Windows, Mac, Linux)
- Uses native system sounds:
  - **Windows**: High-pitched beeps via winsound (supports WAV files)
  - **Mac/Linux**: System beeps or plays MP3 files using built-in players
- Continuous monitoring until alarm time is reached
- Input validation to ensure correct time format

## Requirements

- Python 3.x (no external packages needed!)

## Installation

1. Install Python 3.x if you haven't already

2. Download the `alarm_clock.py` file

3. **(Optional)** Add a custom alarm sound:
   - **Windows**: Place a WAV file named `alarm_sound.wav` in the same directory
   - **Mac/Linux**: Place an MP3 file named `alarm_sound.mp3` in the same directory

That's it! No packages to install.

## Usage

Run the script:
```bash
python alarm_clock.py
```

When prompted, enter your desired alarm time in one of these formats:
- **12-hour format**: `07:30 AM` or `02:15 PM`
- **24-hour format**: `07:30` or `14:15`

The program will continuously check the current time and trigger the alarm when it matches your set time.

## Example

```
Enter the alarm time in HH:MM or HH:MM AM/PM format: 07:30 AM
Setting alarm for 07:30 AM
Wake Up! It's 07:30 AM
```

## Custom Alarm Sound

### Windows
To use your own alarm sound:
1. Find or create a WAV audio file
2. Rename it to `alarm_sound.wav`
3. Place it in the same directory as `alarm_clock.py`

### Mac/Linux
To use your own alarm sound:
1. Find or create an MP3 audio file
2. Rename it to `alarm_sound.mp3`
3. Place it in the same directory as `alarm_clock.py`

**Note**: On Linux, you may need to install an MP3 player:
- Ubuntu/Debian: `sudo apt-get install mpg123`
- Fedora: `sudo dnf install mpg123`
- Arch: `sudo pacman -S mpg123`

Mac users have `afplay` built-in, so no additional installation needed!

## How It Works

1. The program prompts you to enter an alarm time
2. It parses your input to extract hours, minutes, and AM/PM (if provided)
3. It continuously checks the current system time every second
4. When the current time matches your alarm time, it plays the sound and exits

## Key Improvements from Original Code

- **No external dependencies**: Uses built-in Python modules only (no pip install needed)
- **Cross-platform support**: Works on Windows, Mac, and Linux automatically
- **Better input parsing**: Uses `split()` to properly handle spaces and AM/PM
- **Input validation**: Includes try-except block to catch invalid formats
- **Leading zero handling**: Uses `zfill(2)` to ensure consistent hour formatting
- **24-hour format support**: Handles both 12-hour and 24-hour time formats correctly
- **CPU optimization**: Added `time.sleep(1)` to prevent excessive CPU usage
- **Proper format comparison**: Uses correct strftime format codes (%I for 12-hour, %H for 24-hour)
- **Reliable audio**: Uses platform-specific audio methods instead of problematic playsound package

## Troubleshooting

**Alarm doesn't trigger**
- Ensure your time format is correct (HH:MM or HH:MM AM/PM)
- Check that your system time is set correctly
- For single-digit hours, you can use either format (7:30 AM or 07:30 AM)

**No sound when alarm triggers**
- Check your system volume
- The system beep (\a) may be muted in your terminal settings
- **Windows**: Make sure system sounds are enabled in Sound settings
- **Mac/Linux**: Try adding a custom MP3 file (see Custom Alarm Sound section)

**Custom sound file not playing (Linux)**
- Install an MP3 player: `sudo apt-get install mpg123` (Ubuntu/Debian)
- Or use: `sudo apt-get install ffmpeg` for ffplay
- Make sure the MP3 file is named exactly `alarm_sound.mp3`

**Custom sound file not playing (Windows)**
- Windows requires WAV format, not MP3
- Rename your file to `alarm_sound.wav` and use WAV format
- You can convert MP3 to WAV using online converters

## Notes

- The alarm will only trigger once
- After the alarm plays, the program will exit
- Keep the terminal window open for the alarm to work
- The program checks time every second, so the alarm will go off within 1 second of the set time

## License

This project is open source and available for anyone to use and modify.
