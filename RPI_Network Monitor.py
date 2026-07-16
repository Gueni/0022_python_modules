"""
Raspberry Pi Network Status Monitor with LED Indicator
------------------------------------------------------
This module monitors network interfaces on a Raspberry Pi and controls an LED
to indicate connection status. It also displays SSID and IP information.

Hardware Requirements:
- Raspberry Pi with GPIO pins
- LED connected to GPIO pin 21 (BCM numbering)
- Current-limiting resistor (typically 330Ω)

Features:
- Checks both Ethernet (eth0) and WiFi (wlan0) connections
- Displays SSID for WiFi connections
- Shows IP address for connected interfaces
- LED blinking patterns indicate connection status
"""

import os
import socket
import fcntl
import struct
import time
import subprocess
from typing import List, Dict, Optional, Tuple

try:
    import RPi.GPIO as GPIO
except ImportError:
    print("RPi.GPIO module not found. Running in simulation mode.")
    # Create a mock GPIO module for testing without Raspberry Pi
    class MockGPIO:
        BCM = "BCM"
        OUT = "OUT"
        HIGH = 1
        LOW = 0
        
        def __init__(self):
            self.warnings = False
            self.mode = None
            self.pins = {}
        
        def setwarnings(self, flag):
            self.warnings = flag
        
        def setmode(self, mode):
            self.mode = mode
        
        def setup(self, pin, direction):
            self.pins[pin] = 0
        
        def output(self, pin, value):
            self.pins[pin] = value
            status = "ON" if value else "OFF"
            print(f"[SIM] GPIO {pin}: {status}")
        
        def cleanup(self):
            self.pins = {}
    
    GPIO = MockGPIO()


class NetworkMonitor:
    """
    A class to monitor network interfaces and control LED indicators.
    
    This class handles:
    - Checking network interface status
    - Retrieving SSID for WiFi connections
    - Getting IP addresses
    - Controlling LED patterns
    - Managing GPIO cleanup
    """
    
    # GPIO pin number (BCM numbering)
    LED_PIN: int = 21
    
    # Interface names to monitor
    INTERFACES: List[str] = ['eth0', 'wlan0']
    
    # LED timing constants (in seconds)
    BLINK_INTERVAL: float = 0.5
    SHORT_FLASH: float = 0.1
    PAUSE_LONG: float = 2.0
    
    def __init__(self, led_pin: int = 21, interfaces: List[str] = None):
        """
        Initialize the network monitor with GPIO setup.
        
        Args:
            led_pin: GPIO pin number for the LED (BCM numbering)
            interfaces: List of interface names to monitor
        """
        self.led_pin = led_pin
        self.interfaces = interfaces or self.INTERFACES
        self.connected_interfaces: List[str] = []
        self.interface_info: Dict[str, Dict] = {}
        self.running = True
        
        # Setup GPIO
        self._setup_gpio()
    
    def _setup_gpio(self) -> None:
        """Initialize GPIO settings for the LED."""
        GPIO.setwarnings(False)
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.led_pin, GPIO.OUT)
        print(f"GPIO {self.led_pin} configured as output")
    
    def get_wifi_ssid(self, interface: str = 'wlan0') -> Optional[str]:
        """
        Get the SSID of the WiFi network the interface is connected to.
        
        Args:
            interface: WiFi interface name (default: 'wlan0')
            
        Returns:
            SSID string or None if not connected
        """
        try:
            # Using iwconfig to get ESSID
            cmd = f"iwconfig {interface} | grep 'ESSID' | awk '{{print $4}}' | awk -F\\\" '{{print $2}}'"
            ssid = os.popen(cmd).read().strip()
            return ssid if ssid else None
        except Exception as e:
            print(f"Error getting SSID: {e}")
            return None
    
    def get_ip_address(self, interface: str) -> Optional[str]:
        """
        Get the IP address of a specific network interface.
        
        Args:
            interface: Network interface name (e.g., 'eth0', 'wlan0')
            
        Returns:
            IP address string or None if not found
        """
        try:
            # Method 1: Using hostname command
            cmd = f"hostname -I | cut -d' ' -f1"
            ip = subprocess.check_output(cmd, shell=True, text=True).strip()
            return ip if ip else None
        except subprocess.CalledProcessError:
            pass
        
        # Method 2: Using socket and fcntl
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            iface_bytes = interface[:15].encode('utf-8')
            packed = struct.pack('256s', iface_bytes)
            ioctl_result = fcntl.ioctl(s.fileno(), 0x8915, packed)
            ip_bytes = ioctl_result[20:24]
            ip = socket.inet_ntoa(ip_bytes)
            s.close()
            return ip if ip != '0.0.0.0' else None
        except Exception as e:
            print(f"Error getting IP for {interface}: {e}")
            return None
    
    def check_interface_status(self, interface: str) -> bool:
        """
        Check if a network interface is connected and has an IP address.
        
        Args:
            interface: Interface name to check
            
        Returns:
            True if connected, False otherwise
        """
        try:
            # Try to get IP address
            ip = self.get_ip_address(interface)
            
            if ip and ip != '0.0.0.0':
                # Get SSID for WiFi interfaces
                ssid = None
                if interface.startswith('wlan'):
                    ssid = self.get_wifi_ssid(interface)
                
                # Store interface information
                self.interface_info[interface] = {
                    'ip': ip,
                    'ssid': ssid,
                    'connected': True
                }
                
                print(f"{interface} is connected")
                if ssid:
                    print(f"   SSID: {ssid}")
                print(f"   IP: {ip}")
                
                return True
            else:
                self.interface_info[interface] = {
                    'ip': None,
                    'ssid': None,
                    'connected': False
                }
                return False
                
        except Exception as e:
            print(f"Error checking {interface}: {e}")
            self.interface_info[interface] = {
                'ip': None,
                'ssid': None,
                'connected': False,
                'error': str(e)
            }
            return False
    
    def led_blink_pattern(self, pattern: str = 'connected') -> None:
        """
        Control LED blinking pattern based on connection status.
        
        Patterns:
        - 'connected': Slow blink (alternating)
        - 'connecting': Fast blink
        - 'error': Single flash
        - 'off': LED off
        - 'on': LED on
        
        Args:
            pattern: String indicating the desired pattern
        """
        if pattern == 'connected':
            # Slow blink pattern for connected state
            GPIO.output(self.led_pin, GPIO.HIGH)
            time.sleep(self.BLINK_INTERVAL)
            GPIO.output(self.led_pin, GPIO.LOW)
            time.sleep(self.BLINK_INTERVAL)
            
        elif pattern == 'connecting':
            # Fast blink while connecting
            GPIO.output(self.led_pin, GPIO.HIGH)
            time.sleep(0.1)
            GPIO.output(self.led_pin, GPIO.LOW)
            time.sleep(0.1)
            
        elif pattern == 'error':
            # Single short flash for error
            GPIO.output(self.led_pin, GPIO.HIGH)
            time.sleep(self.SHORT_FLASH)
            GPIO.output(self.led_pin, GPIO.LOW)
            time.sleep(self.SHORT_FLASH)
            
        elif pattern == 'off':
            GPIO.output(self.led_pin, GPIO.LOW)
            time.sleep(0.1)
            
        elif pattern == 'on':
            GPIO.output(self.led_pin, GPIO.HIGH)
            time.sleep(0.1)
    
    def monitor_interface(self, interface: str) -> bool:
        """
        Monitor a single network interface and update LED accordingly.
        
        Args:
            interface: Interface name to monitor
            
        Returns:
            True if connected, False otherwise
        """
        connected = self.check_interface_status(interface)
        
        if connected:
            self.connected_interfaces.append(interface)
            # Blink LED slowly for connected status
            self.led_blink_pattern('connected')
        else:
            print(f"{interface} is not connected")
            # Quick flash for disconnected
            self.led_blink_pattern('error')
        
        return connected
    
    def monitor_all_interfaces(self) -> bool:
        """
        Monitor all configured network interfaces.
        
        Returns:
            True if at least one interface is connected
        """
        self.connected_interfaces = []
        any_connected = False
        
        for interface in self.interfaces:
            if self.monitor_interface(interface):
                any_connected = True
        
        return any_connected
    
    def run_continuous_monitor(self, check_interval: float = 5.0) -> None:
        """
        Run continuous network monitoring with periodic checks.
        
        Args:
            check_interval: Time between status checks (seconds)
        """
        print("\n🔍 Starting continuous network monitoring...")
        print(f"   Checking every {check_interval} seconds")
        print("   Press Ctrl+C to stop\n")
        
        try:
            while self.running:
                # Check all interfaces
                connected = self.monitor_all_interfaces()
                
                if connected:
                    # If connected, blink LED continuously
                    for _ in range(int(check_interval / (self.BLINK_INTERVAL * 2))):
                        if not self.running:
                            break
                        self.led_blink_pattern('connected')
                else:
                    # If no connection, show error pattern and wait
                    print("No network interfaces connected!")
                    for _ in range(3):
                        if not self.running:
                            break
                        self.led_blink_pattern('error')
                    time.sleep(check_interval)
                
                # Print current status summary
                self.print_status_summary()
                
        except KeyboardInterrupt:
            print("\n\nMonitoring stopped by user")
            self.stop()
    
    def print_status_summary(self) -> None:
        """Print a summary of all monitored interfaces."""
        print("\n" + "-"*60)
        print("NETWORK STATUS SUMMARY")
        print("-"*60)
        
        for interface, info in self.interface_info.items():
            status = "Connected" if info.get('connected') else " Disconnected"
            print(f"\n{interface}: {status}")
            if info.get('ip'):
                print(f"  IP: {info['ip']}")
            if info.get('ssid'):
                print(f"  SSID: {info['ssid']}")
        
        if self.connected_interfaces:
            print(f"\nConnected interfaces: {', '.join(self.connected_interfaces)}")
        else:
            print("\nNo interfaces connected")
        print("-"*60 + "\n")
    
    def stop(self) -> None:
        """Stop monitoring and cleanup GPIO."""
        self.running = False
        GPIO.output(self.led_pin, GPIO.LOW)
        GPIO.cleanup()
        print(" GPIO cleaned up")
    
    def __del__(self):
        """Cleanup on object destruction."""
        self.stop()


def main():
    """
    Main function to run the network monitor.
    """
    print("="*70)
    print("RASPBERRY PI NETWORK MONITOR")
    print("="*70)
    print(f"LED connected to GPIO {NetworkMonitor.LED_PIN}")
    print(f"Monitoring interfaces: {NetworkMonitor.INTERFACES}")
    print("="*70)
    
    # Create monitor instance
    monitor = NetworkMonitor()
    
    try:
        # Initial check
        print("\n📡 Performing initial network check...")
        monitor.monitor_all_interfaces()
        
        # Start continuous monitoring
        monitor.run_continuous_monitor(check_interval=3.0)
        
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user")
    except Exception as e:
        print(f"\nAn error occurred: {e}")
    finally:
        # Cleanup
        monitor.stop()
        print("\nNetwork monitor stopped")


if __name__ == "__main__":
    # Check if running on a Raspberry Pi
    try:
        import RPi.GPIO as GPIO
        print("Running on Raspberry Pi with GPIO support")
    except (ImportError, RuntimeError):
        print("Running in simulation mode (GPIO not available)")
    
    main()