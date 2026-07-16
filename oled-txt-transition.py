"""
Raspberry Pi OLED System Monitor with Image Support
---------------------------------------------------
This module displays system information on an SSD1306 OLED display connected via I2C.
It shows WiFi SSID, IP addresses, CPU load, memory usage, and disk usage with a
rotating display. Includes logo display and formatted layouts.

Hardware Requirements:
- Raspberry Pi with I2C enabled
- 128x64 or 128x32 OLED display (SSD1306)
- Connected via I2C (SDA/SCL pins)

Features:
- Displays SSID and IP for both WiFi and Ethernet
- Shows CPU load, memory usage, and disk usage
- Displays a logo image
- Clean formatting with proper error handling
"""

import os
import math
import time
import subprocess
from time import sleep
from typing import Optional, Dict, Any

# Try to import required modules
try:
    from smbus import SMBus
    from lib_oled96 import ssd1306
    from PIL import ImageFont, ImageDraw, Image
    OLED_AVAILABLE = True
except ImportError as e:
    print(f"Warning: Required module not found: {e}")
    print("Running in simulation mode")
    OLED_AVAILABLE = False
    
    # Mock classes for simulation
    class MockSMBus:
        def __init__(self, bus):
            pass
    
    class MockSSD1306:
        def __init__(self, bus):
            self.width = 128
            self.height = 64
            self.canvas = None
        
        def display(self):
            print("[OLED] Display updated")
        
        def cls(self):
            print("[OLED] Screen cleared")
    
    class MockImage:
        @staticmethod
        def open(path):
            return MockImage()
        
        def convert(self, mode):
            return self
    
    class MockImageDraw:
        @staticmethod
        def Draw(image):
            return MockImageDraw()
        
        def rectangle(self, bbox, outline=0, fill=0):
            print(f"[OLED] Rectangle: {bbox}")
        
        def text(self, position, text, font=None, fill=0):
            print(f"[OLED] Text at {position}: {text}")
        
        def bitmap(self, position, image, fill=0):
            print(f"[OLED] Bitmap at {position}")
    
    class MockImageFont:
        @staticmethod
        def truetype(font_path, size):
            return None
    
    SMBus = MockSMBus
    ssd1306 = MockSSD1306
    Image = MockImage
    ImageDraw = MockImageDraw
    ImageFont = MockImageFont


class SystemMonitor:
    """
    A class to monitor system information and display it on an OLED screen.
    
    This class handles:
    - Retrieving system information (IP, SSID, CPU, Memory, Disk)
    - Displaying information on OLED with proper formatting
    - Managing display rotation with images and text
    - Error handling and recovery
    """
    
    # OLED display dimensions
    OLED_WIDTH = 128
    OLED_HEIGHT = 64
    
    # Display timing (in seconds)
    DISPLAY_DURATION = 4
    CLEAR_DELAY = 0.5
    
    # Font settings
    FONT_PATH = 'FreeMono.ttf'
    FONT_SIZE = 14
    
    def __init__(self, i2c_bus: int = 1, font_path: str = None):
        """
        Initialize the system monitor with OLED display.
        
        Args:
            i2c_bus: I2C bus number (1 for Raspberry Pi)
            font_path: Path to TrueType font file
        """
        self.i2c_bus = i2c_bus
        self.font_path = font_path or self.FONT_PATH
        self.oled = None
        self.draw = None
        self.font = None
        self.width = self.OLED_WIDTH
        self.height = self.OLED_HEIGHT
        self.padding = 2
        
        # Initialize display
        self._setup_display()
    
    def _setup_display(self) -> None:
        """Initialize the OLED display and drawing objects."""
        try:
            i2cbus = SMBus(self.i2c_bus)
            self.oled = ssd1306(i2cbus)
            self.width = self.oled.width
            self.height = self.oled.height
            
            # Get drawing canvas
            self.draw = self.oled.canvas
            
            # Load font
            try:
                self.font = ImageFont.truetype(self.font_path, self.FONT_SIZE)
            except Exception:
                # Use default font if truetype fails
                print("Warning: Using default font")
                self.font = ImageFont.load_default()
            
            # Clear and initialize display
            self.oled.cls()
            self.oled.display()
            
            print("OLED display initialized successfully")
            
        except Exception as e:
            print(f"Warning: Failed to initialize OLED: {e}")
            print("Running in simulation mode")
            self.oled = ssd1306(None)
            self.draw = ImageDraw.Draw(Image.new('1', (128, 64)))
            self.font = ImageFont.load_default()
    
    def get_wifi_ssid(self, interface: str = 'wlan0') -> str:
        """
        Get the SSID of the connected WiFi network.
        
        Args:
            interface: Network interface name
            
        Returns:
            SSID string or empty string if not connected
        """
        try:
            cmd = f"iwconfig {interface} | grep 'ESSID' | awk '{{print $4}}' | awk -F\\\" '{{print $2}}'"
            ssid = os.popen(cmd).read().strip()
            return ssid if ssid else "Not Connected"
        except Exception as e:
            print(f"Error getting SSID: {e}")
            return "Error"
    
    def get_ip_address(self, interface: str = 'wlan0') -> str:
        """
        Get the IP address of a network interface.
        
        Args:
            interface: Network interface name
            
        Returns:
            IP address string or empty string if not found
        """
        try:
            # Using ifconfig
            cmd = f"ifconfig {interface} | grep 'inet ' | awk '{{print $2}}'"
            ip = os.popen(cmd).read().strip()
            
            if ip:
                return ip
            
            # Alternative using hostname
            cmd = "hostname -I | cut -d' ' -f1"
            ip = subprocess.check_output(cmd, shell=True, text=True).strip()
            return ip if ip else "No IP"
            
        except Exception as e:
            print(f"Error getting IP: {e}")
            return "Error"
    
    def get_cpu_load(self) -> str:
        """
        Get the CPU load average as a percentage.
        
        Returns:
            Formatted CPU load string
        """
        try:
            # Using top command
            cmd = "top -bn1 | grep 'load average' | awk '{printf \"CPU Load: %.2f%%\", $(NF-2)*100}'"
            cpu = subprocess.check_output(cmd, shell=True, text=True).strip()
            
            if not cpu:
                # Alternative using /proc/loadavg
                with open('/proc/loadavg', 'r') as f:
                    load = float(f.read().split()[0])
                    cpu = f"CPU Load: {load*100:.1f}%"
            
            return cpu
        except Exception as e:
            print(f"Error getting CPU load: {e}")
            return "CPU Load: N/A"
    
    def get_memory_usage(self) -> str:
        """
        Get memory usage information.
        
        Returns:
            Formatted memory usage string
        """
        try:
            # Using free command
            cmd = "free -m | awk 'NR==2{printf \"Mem: %s/%sMB %.1f%%\", $3,$2,$3*100/$2}'"
            memory = subprocess.check_output(cmd, shell=True, text=True).strip()
            return memory
        except Exception as e:
            print(f"Error getting memory: {e}")
            return "Mem: N/A"
    
    def get_disk_usage(self) -> str:
        """
        Get disk usage information.
        
        Returns:
            Formatted disk usage string
        """
        try:
            # Using df command
            cmd = "df -h | awk '$NF==\"/\"{printf \"Disk: %s/%sGB %s\", $3,$2,$5}'"
            disk = subprocess.check_output(cmd, shell=True, text=True).strip()
            return disk
        except Exception as e:
            print(f"Error getting disk: {e}")
            return "Disk: N/A"
    
    def get_temperature(self) -> str:
        """
        Get the Raspberry Pi CPU temperature.
        
        Returns:
            Formatted temperature string
        """
        try:
            with open('/sys/class/thermal/thermal_zone0/temp', 'r') as f:
                temp = float(f.read().strip()) / 1000.0
                return f"Temp: {temp:.1f}C"
        except Exception:
            return "Temp: N/A"
    
    def get_system_info(self) -> Dict[str, str]:
        """
        Get all system information.
        
        Returns:
            Dictionary containing all system info
        """
        wifi_ssid = self.get_wifi_ssid('wlan0')
        wifi_ip = self.get_ip_address('wlan0')
        eth_ssid = self.get_wifi_ssid('eth0')
        eth_ip = self.get_ip_address('eth0')
        
        return {
            'wifi_ssid': wifi_ssid,
            'wifi_ip': wifi_ip,
            'eth_ssid': eth_ssid,
            'eth_ip': eth_ip,
            'cpu': self.get_cpu_load(),
            'memory': self.get_memory_usage(),
            'disk': self.get_disk_usage(),
            'temp': self.get_temperature()
        }
    
    def draw_text(self, text: str, x: int = None, y: int = None, 
                  font=None, fill: int = 1) -> None:
        """
        Draw text on the OLED display.
        
        Args:
            text: Text to display
            x: X position (default: padding)
            y: Y position (default: padding)
            font: Font to use (default: self.font)
            fill: Fill color (1 for white, 0 for black)
        """
        if self.draw is None:
            return
        
        try:
            if x is None:
                x = self.padding
            if y is None:
                y = self.padding
            if font is None:
                font = self.font
            
            self.draw.text((x, y), text, font=font, fill=fill)
            
        except Exception as e:
            print(f"Error drawing text: {e}")
    
    def draw_rectangle(self, x1: int = 0, y1: int = 0, 
                       x2: int = None, y2: int = None,
                       outline: int = 255, fill: int = 0) -> None:
        """
        Draw a rectangle on the OLED display.
        
        Args:
            x1, y1: Top-left corner
            x2, y2: Bottom-right corner (default: display edges)
            outline: Outline color (255 for white)
            fill: Fill color (0 for black)
        """
        if self.draw is None:
            return
        
        try:
            if x2 is None:
                x2 = self.width - 1
            if y2 is None:
                y2 = self.height - 1
            
            self.draw.rectangle((x1, y1, x2, y2), outline=outline, fill=fill)
            
        except Exception as e:
            print(f"Error drawing rectangle: {e}")
    
    def draw_bitmap(self, image_path: str, x: int, y: int, fill: int = 0) -> None:
        """
        Draw a bitmap image on the OLED display.
        
        Args:
            image_path: Path to the image file
            x, y: Position to place the image
            fill: Fill color (0 for black)
        """
        if self.draw is None:
            return
        
        try:
            image = Image.open(image_path).convert('1')
            self.draw.bitmap((x, y), image, fill=fill)
            
        except Exception as e:
            print(f"Error drawing bitmap: {e}")
    
    def display_welcome(self) -> None:
        """Display a welcome screen."""
        try:
            self.oled.cls()
            
            # Draw border
            self.draw_rectangle()
            
            # Display title
            self.draw_text('SYSTEM MONITOR', x=5, y=20)
            self.draw_text('v1.0', x=50, y=40)
            
            self.oled.display()
            sleep(2)
            
        except Exception as e:
            print(f"Error displaying welcome: {e}")
    
    def display_logo(self, logo_path: str = 'pi_logo.png') -> None:
        """
        Display a logo image on the OLED.
        
        Args:
            logo_path: Path to the logo image file
        """
        try:
            self.oled.cls()
            self.draw_bitmap(logo_path, 32, 0)
            self.oled.display()
            sleep(3)
            
        except Exception as e:
            print(f"Error displaying logo: {e}")
            # Fallback to text
            self.oled.cls()
            self.draw_text('RASPBERRY PI', x=5, y=20)
            self.oled.display()
            sleep(3)
    
    def display_info_screen(self, title: str, value: str) -> None:
        """
        Display an information screen with title and value.
        
        Args:
            title: The title/label
            value: The value to display
        """
        try:
            self.oled.cls()
            
            # Display title
            self.draw_text(title, x=5, y=0)
            
            # Display value (with wrapping if too long)
            max_width = self.width - 10
            if len(value) * 8 > max_width:  # Approximate character width
                # Split into two lines if too long
                mid = len(value) // 2
                self.draw_text(value[:mid], x=5, y=20)
                self.draw_text(value[mid:], x=5, y=35)
            else:
                self.draw_text(value, x=5, y=20)
            
            self.oled.display()
            sleep(self.DISPLAY_DURATION)
            
        except Exception as e:
            print(f"Error displaying info: {e}")
    
    def run_monitor(self, loop: bool = True) -> None:
        """
        Run the continuous monitoring and display loop.
        
        Args:
            loop: If True, run indefinitely; otherwise run once
        """
        print("\nStarting System Monitor...")
        print("Press Ctrl+C to stop\n")
        
        try:
            # Display welcome and logo
            self.display_welcome()
            self.display_logo()
            
            info_screens = [
                ('WIFI SSID', lambda: self.get_wifi_ssid('wlan0')),
                ('WIFI IP', lambda: self.get_ip_address('wlan0')),
                ('ETH IP', lambda: self.get_ip_address('eth0')),
                ('CPU', self.get_cpu_load),
                ('MEMORY', self.get_memory_usage),
                ('DISK', self.get_disk_usage),
                ('TEMP', self.get_temperature)
            ]
            
            while True:
                for title, info_func in info_screens:
                    try:
                        value = info_func()
                        self.display_info_screen(title, value)
                        
                        # Clear screen between displays
                        self.oled.cls()
                        sleep(0.5)
                        
                    except Exception as e:
                        print(f"Error in display loop: {e}")
                        continue
                
                if not loop:
                    break
                
                # Brief pause before repeating
                sleep(1)
                
        except KeyboardInterrupt:
            print("\nMonitoring stopped by user")
        except Exception as e:
            print(f"Error in monitor loop: {e}")
        finally:
            self.cleanup()
    
    def cleanup(self) -> None:
        """Cleanup and clear the display."""
        try:
            if self.oled:
                self.oled.cls()
                self.oled.display()
                print("OLED display cleared")
        except Exception as e:
            print(f"Error during cleanup: {e}")


def main():
    """
    Main function to run the system monitor.
    """
    print("="*70)
    print("RASPBERRY PI OLED SYSTEM MONITOR")
    print("="*70)
    print(f"Display: 128x64 OLED")
    print(f"Update interval: {SystemMonitor.DISPLAY_DURATION}s")
    print("="*70)
    
    # Create and run monitor
    monitor = SystemMonitor()
    monitor.run_monitor()


if __name__ == "__main__":
    main()