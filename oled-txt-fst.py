"""
Raspberry Pi OLED System Monitor
--------------------------------
This module displays system information on a 128x32 OLED display connected to a Raspberry Pi.
It shows SSID, IP address, CPU load, and memory usage in a rotating manner.

Hardware Requirements:
- Raspberry Pi with I2C enabled
- 128x32 OLED display (SSD1306)
- Connected via I2C (SDA/SCL pins)

Features:
- Displays WiFi SSID and IP address
- Shows CPU load percentage
- Shows memory usage
- Auto-rotating display with clear formatting
- Error handling for missing modules
"""

import time
import os
import subprocess
from typing import Optional, Dict, Any

# Try to import OLED display modules
try:
    import busio
    from board import SCL, SDA
    from oled_text import OledText, Layout32, BigLine, SmallLine
    OLED_AVAILABLE = True
except ImportError:
    print(" OLED modules not found. Running in simulation mode.")
    OLED_AVAILABLE = False
    
    # Mock classes for simulation
    class MockI2C:
        pass
    
    class MockOledText:
        def __init__(self, i2c, width, height):
            self.width = width
            self.height = height
            self.text_content = []
        
        def text(self, content, line=0):
            self.text_content.append(content)
            print(f"[OLED] Line {line}: {content}")
        
        def clear(self):
            self.text_content = []
            print("[OLED] Cleared")
        
        def layout(self, layout):
            pass
    
    busio = type('MockBusio', (), {})()
    board = type('MockBoard', (), {'SCL': None, 'SDA': None})()
    OledText = MockOledText
    Layout32 = None
    BigLine = None
    SmallLine = None


class SystemMonitor:
    """
    A class to monitor and display system information on an OLED screen.
    
    This class handles:
    - Retrieving system information (IP, SSID, CPU, Memory, Disk)
    - Displaying information on OLED
    - Managing display rotation
    - Error handling and recovery
    """
    
    # OLED display dimensions
    OLED_WIDTH = 128
    OLED_HEIGHT = 32
    
    # Display timing (in seconds)
    DISPLAY_DURATION = 3.0
    CLEAR_DELAY = 0.5
    
    def __init__(self, oled_device=None):
        """
        Initialize the system monitor with OLED display.
        
        Args:
            oled_device: OLED display object (creates one if not provided)
        """
        self.oled = oled_device
        self.info_cache = {}
        
        if self.oled is None and OLED_AVAILABLE:
            self._setup_oled()
        elif self.oled is None:
            print(" Running in simulation mode")
            # Create mock OLED for simulation
            self.oled = MockOledText(None, self.OLED_WIDTH, self.OLED_HEIGHT)
    
    def _setup_oled(self) -> None:
        """Initialize the OLED display."""
        try:
            i2c = busio.I2C(SCL, SDA)
            self.oled = OledText(i2c, self.OLED_WIDTH, self.OLED_HEIGHT)
            
            # Configure layout for 32-pixel display
            if hasattr(self.oled, 'layout'):
                self.oled.layout = {
                    1: SmallLine(0, 0),
                    2: BigLine(5, 15, font="Arimo.ttf", size=24),
                    3: BigLine(5, 40, font="Arimo.ttf", size=18)
                }
            
            print(" OLED display initialized successfully")
            
            # Show startup message
            self.oled.text('System Monitor', 1)
            time.sleep(1)
            self.oled.clear()
            
        except Exception as e:
            print(f" Failed to initialize OLED: {e}")
            # Fallback to simulation
            self.oled = MockOledText(None, self.OLED_WIDTH, self.OLED_HEIGHT)
    
    def get_wifi_ssid(self) -> Optional[str]:
        """
        Get the SSID of the connected WiFi network.
        
        Returns:
            SSID string or None if not connected
        """
        try:
            # Using iwconfig to get ESSID
            cmd = "iwconfig wlan0 | grep 'ESSID' | awk '{print $4}' | awk -F\\\" '{print $2}'"
            ssid = os.popen(cmd).read().strip()
            return ssid if ssid else "Not Connected"
        except Exception as e:
            print(f" Error getting SSID: {e}")
            return "Error"
    
    def get_ip_address(self, interface: str = 'wlan0') -> Optional[str]:
        """
        Get the IP address of a network interface.
        
        Args:
            interface: Network interface name (default: 'wlan0')
            
        Returns:
            IP address string or None if not found
        """
        try:
            # Method 1: Using ifconfig
            cmd = f"ifconfig {interface} | grep 'inet ' | awk '{{print $2}}'"
            ip = os.popen(cmd).read().strip()
            
            if ip:
                return ip
            
            # Method 2: Using hostname
            cmd = "hostname -I | cut -d' ' -f1"
            ip = subprocess.check_output(cmd, shell=True, text=True).strip()
            return ip if ip else "No IP"
            
        except Exception as e:
            print(f" Error getting IP: {e}")
            return "Error"
    
    def get_cpu_load(self) -> str:
        """
        Get the CPU load average.
        
        Returns:
            Formatted CPU load string
        """
        try:
            # Using top command for load average
            cmd = "top -bn1 | grep 'load average' | awk '{printf \"CPU: %.2f%%\", $(NF-2)*100}'"
            cpu = subprocess.check_output(cmd, shell=True, text=True).strip()
            
            if not cpu:
                # Alternative method using /proc/loadavg
                with open('/proc/loadavg', 'r') as f:
                    load = f.read().split()[0]
                    cpu = f"CPU: {float(load)*100:.1f}%"
            
            return cpu
        except Exception as e:
            print(f" Error getting CPU load: {e}")
            return "CPU: N/A"
    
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
            print(f" Error getting memory: {e}")
            return "Mem: N/A"
    
    def get_disk_usage(self) -> str:
        """
        Get disk usage information.
        
        Returns:
            Formatted disk usage string
        """
        try:
            # Using df command
            cmd = "df -h | awk '$NF==\"/\"{printf \"Disk: %s/%s %s\", $3,$2,$5}'"
            disk = subprocess.check_output(cmd, shell=True, text=True).strip()
            return disk
        except Exception as e:
            print(f" Error getting disk: {e}")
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
                return f"Temp: {temp:.1f}°C"
        except Exception:
            return "Temp: N/A"
    
    def get_uptime(self) -> str:
        """
        Get system uptime.
        
        Returns:
            Formatted uptime string
        """
        try:
            with open('/proc/uptime', 'r') as f:
                uptime_seconds = float(f.read().split()[0])
                hours = int(uptime_seconds // 3600)
                minutes = int((uptime_seconds % 3600) // 60)
                return f"Uptime: {hours}h {minutes}m"
        except Exception:
            return "Uptime: N/A"
    
    def get_all_info(self) -> Dict[str, str]:
        """
        Get all system information.
        
        Returns:
            Dictionary containing all system info
        """
        return {
            'ssid': self.get_wifi_ssid(),
            'ip': self.get_ip_address(),
            'cpu': self.get_cpu_load(),
            'memory': self.get_memory_usage(),
            'disk': self.get_disk_usage(),
            'temp': self.get_temperature(),
            'uptime': self.get_uptime()
        }
    
    def display_info(self, info_type: str, info_value: str) -> None:
        """
        Display information on the OLED screen.
        
        Args:
            info_type: Type of information (e.g., 'SSID', 'IP')
            info_value: The value to display
        """
        if self.oled is None:
            return
        
        try:
            # Clear the display
            self.oled.clear()
            
            # Display the information
            display_text = f"{info_type}: {info_value}"
            
            # Truncate if too long for display
            max_length = 21  # Approximate characters for 128px width
            if len(display_text) > max_length:
                display_text = display_text[:max_length-3] + "..."
            
            self.oled.text(display_text, 1)
            
            # Also print to console for debugging
            print(f"Display: {display_text}")
            
        except Exception as e:
            print(f" Error displaying on OLED: {e}")
    
    def run_monitor(self, interval: float = 3.0) -> None:
        """
        Run the continuous monitoring and display loop.
        
        Args:
            interval: Time between display updates (seconds)
        """
        print("\n Starting System Monitor...")
        print("   Press Ctrl+C to stop\n")
        
        display_order = [
            ('SSID', self.get_wifi_ssid),
            ('IP', self.get_ip_address),
            ('CPU', self.get_cpu_load),
            ('Memory', self.get_memory_usage),
            ('Disk', self.get_disk_usage),
            ('Temp', self.get_temperature),
            ('Uptime', self.get_uptime)
        ]
        
        try:
            while True:
                for info_type, info_func in display_order:
                    if not self.running:
                        break
                    
                    # Get the information
                    try:
                        info_value = info_func()
                    except Exception as e:
                        info_value = f"Error: {str(e)[:20]}"
                    
                    # Display it
                    self.display_info(info_type, info_value)
                    
                    # Wait before next display
                    time.sleep(interval)
                    
                    # Add a small pause for readability
                    if info_type != display_order[-1][0]:
                        time.sleep(0.5)
                
        except KeyboardInterrupt:
            print("\n\n Monitoring stopped by user")
            self.stop()
    
    def stop(self) -> None:
        """Stop the monitor and cleanup."""
        self.running = False
        if self.oled:
            self.oled.clear()
            print(" OLED display cleared")
    
    def __enter__(self):
        """Context manager entry."""
        self.running = True
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit - cleanup."""
        self.stop()


def main():
    """
    Main function to run the system monitor.
    """
    print("="*70)
    print("RASPBERRY PI OLED SYSTEM MONITOR")
    print("="*70)
    print(f"Display: 128x{SystemMonitor.OLED_HEIGHT} OLED")
    print(f"Update interval: {SystemMonitor.DISPLAY_DURATION}s")
    print("="*70)
    
    # Check if running on a Raspberry Pi
    try:
        import board
        print(" Running on Raspberry Pi with I2C support")
    except (ImportError, RuntimeError):
        print(" Running in simulation mode (I2C not available)")
    
    # Create and run the monitor
    with SystemMonitor() as monitor:
        # Show initial information
        print("\n Initial system information:")
        info = monitor.get_all_info()
        for key, value in info.items():
            print(f"  {key}: {value}")
        
        # Start the continuous monitoring
        monitor.run_monitor(interval=3.0)
    
    print("\n System monitor stopped")


if __name__ == "__main__":
    main()