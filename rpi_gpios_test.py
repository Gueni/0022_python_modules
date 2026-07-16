"""
Raspberry Pi GPIO Testing Script
---------------------------------
This module tests GPIO pins on a Raspberry Pi by sequentially turning them on and off.
Useful for hardware verification, LED testing, or general GPIO troubleshooting.

Hardware Requirements:
- Raspberry Pi with GPIO pins
- LEDs connected to GPIO pins (with current-limiting resistors)
- Or use a multimeter to check pin voltages

Features:
- Sequential testing of multiple GPIO pins
- Configurable test duration
- Error handling for GPIO setup
- Comprehensive logging
"""

import RPi.GPIO as GPIO
from time import sleep
import sys
from typing import List, Optional, Dict, Any

try:
    import RPi.GPIO as GPIO
except ImportError:
    print("Warning: RPi.GPIO module not found. Running in simulation mode.")
    # Create mock GPIO for testing without Raspberry Pi
    class MockGPIO:
        BCM = "BCM"
        OUT = "OUT"
        HIGH = 1
        LOW = 0
        pins = {}
        
        @classmethod
        def setmode(cls, mode):
            print(f"[SIM] GPIO mode set to: {mode}")
        
        @classmethod
        def setup(cls, pin, direction):
            cls.pins[pin] = 0
            print(f"[SIM] GPIO {pin} setup as {direction}")
        
        @classmethod
        def output(cls, pin, value):
            cls.pins[pin] = value
            status = "HIGH" if value else "LOW"
            print(f"[SIM] GPIO {pin}: {status}")
        
        @classmethod
        def cleanup(cls):
            cls.pins = {}
            print("[SIM] GPIO cleaned up")
    
    GPIO = MockGPIO()


class GPIOTester:
    """
    A class to test GPIO pins on a Raspberry Pi.
    
    This class handles:
    - Setting up GPIO pins as outputs
    - Sequentially testing pins
    - Error handling and recovery
    - Simulation mode for testing without hardware
    """
    
    # Default GPIO pins to test (BCM numbering)
    DEFAULT_PINS = [2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17, 18, 19, 20, 21]
    
    def __init__(self, pins: Optional[List[int]] = None, 
                 mode: str = 'BCM', test_duration: float = 2.0):
        """
        Initialize the GPIO tester.
        
        Args:
            pins: List of GPIO pin numbers to test (default: DEFAULT_PINS)
            mode: GPIO mode ('BCM' or 'BOARD', default: 'BCM')
            test_duration: Duration to keep each pin HIGH (seconds)
        """
        self.pins = pins or self.DEFAULT_PINS
        self.mode = mode
        self.test_duration = test_duration
        self.pin_states = {}
        self.simulation_mode = not hasattr(GPIO, 'RPI_INFO')
        
        print("="*70)
        print("RASPBERRY PI GPIO TESTER")
        print("="*70)
        print(f"Mode: {mode}")
        print(f"Pins to test: {len(self.pins)} pins")
        print(f"Test duration: {test_duration}s per pin")
        print(f"Simulation mode: {self.simulation_mode}")
        print("="*70)
    
    def setup(self) -> None:
        """Setup GPIO pins as outputs."""
        try:
            # Set GPIO mode
            if self.mode == 'BCM':
                GPIO.setmode(GPIO.BCM)
            else:
                GPIO.setmode(GPIO.BOARD)
            
            # Setup each pin as output
            for pin in self.pins:
                GPIO.setup(pin, GPIO.OUT)
                self.pin_states[pin] = GPIO.LOW
                print(f" GPIO {pin} setup as output")
            
            print(f"\n All {len(self.pins)} pins setup successfully")
            
        except Exception as e:
            print(f" Error during GPIO setup: {e}")
            self.cleanup()
            sys.exit(1)
    
    def test_pin(self, pin: int) -> bool:
        """
        Test a single GPIO pin by turning it HIGH then LOW.
        
        Args:
            pin: GPIO pin number to test
            
        Returns:
            True if test passed, False otherwise
        """
        try:
            print(f"\nTesting GPIO {pin}...")
            
            # Turn pin HIGH
            GPIO.output(pin, GPIO.HIGH)
            self.pin_states[pin] = GPIO.HIGH
            print(f"  → GPIO {pin} set to HIGH")
            
            # Wait
            sleep(self.test_duration)
            
            # Turn pin LOW
            GPIO.output(pin, GPIO.LOW)
            self.pin_states[pin] = GPIO.LOW
            print(f"  → GPIO {pin} set to LOW")
            
            # Wait briefly before next pin
            sleep(0.5)
            
            return True
            
        except Exception as e:
            print(f" Error testing GPIO {pin}: {e}")
            return False
    
    def test_all_pins(self, custom_durations: Optional[Dict[int, float]] = None) -> Dict[int, bool]:
        """
        Test all GPIO pins sequentially.
        
        Args:
            custom_durations: Dictionary of pin-specific durations
            
        Returns:
            Dictionary mapping pin numbers to test results
        """
        results = {}
        total_pins = len(self.pins)
        
        print(f"\nStarting sequential test of {total_pins} pins...")
        print("-"*70)
        
        for i, pin in enumerate(self.pins, 1):
            print(f"\n[{i}/{total_pins}] Testing GPIO {pin}")
            
            # Use custom duration if specified
            duration = custom_durations.get(pin, self.test_duration) if custom_durations else self.test_duration
            
            # Test the pin
            result = self.test_pin(pin)
            results[pin] = result
            
            # Show progress
            status = " PASS" if result else "✗ FAIL"
            print(f"  → Result: {status}")
        
        return results
    
    def test_pins_parallel(self, duration: float = 1.0) -> None:
        """
        Test multiple pins in parallel by turning them all on and off together.
        
        Args:
            duration: Duration to keep pins HIGH (seconds)
        """
        print(f"\nTesting all pins in parallel for {duration}s...")
        print("-"*70)
        
        try:
            # Turn all pins HIGH
            print("Turning all pins HIGH...")
            for pin in self.pins:
                GPIO.output(pin, GPIO.HIGH)
                self.pin_states[pin] = GPIO.HIGH
                print(f"  GPIO {pin}: HIGH")
            
            sleep(duration)
            
            # Turn all pins LOW
            print("Turning all pins LOW...")
            for pin in self.pins:
                GPIO.output(pin, GPIO.LOW)
                self.pin_states[pin] = GPIO.LOW
                print(f"  GPIO {pin}: LOW")
            
            print("\n Parallel test complete")
            
        except Exception as e:
            print(f" Error during parallel test: {e}")
    
    def test_pattern(self, pattern: List[int], duration: float = 0.5) -> None:
        """
        Test a specific pattern of pin activations.
        
        Args:
            pattern: List of pin numbers to activate in sequence
            duration: Duration to keep each pin active
        """
        print(f"\nTesting custom pattern with {len(pattern)} steps...")
        print("-"*70)
        
        try:
            for step, pin in enumerate(pattern, 1):
                print(f"Step {step}: Activating GPIO {pin}")
                
                # Turn on current pin
                GPIO.output(pin, GPIO.HIGH)
                self.pin_states[pin] = GPIO.HIGH
                print(f"  GPIO {pin}: HIGH")
                
                sleep(duration)
                
                # Turn off all pins
                for p in self.pins:
                    GPIO.output(p, GPIO.LOW)
                    self.pin_states[p] = GPIO.LOW
                
                sleep(0.2)
            
            print(" Pattern test complete")
            
        except Exception as e:
            print(f" Error during pattern test: {e}")
    
    def cleanup(self) -> None:
        """Cleanup GPIO settings."""
        try:
            # Turn all pins LOW
            for pin in self.pins:
                GPIO.output(pin, GPIO.LOW)
            
            # Cleanup
            GPIO.cleanup()
            print("\n GPIO cleaned up successfully")
            
        except Exception as e:
            print(f" Error during cleanup: {e}")
    
    def generate_test_report(self, results: Dict[int, bool]) -> None:
        """
        Generate a summary report of the test results.
        
        Args:
            results: Dictionary mapping pin numbers to test results
        """
        print("\n" + "="*70)
        print("TEST RESULTS SUMMARY")
        print("="*70)
        
        passed = sum(1 for result in results.values() if result)
        failed = len(results) - passed
        
        print(f"Total pins tested: {len(results)}")
        print(f" Passed: {passed}")
        print(f"✗ Failed: {failed}")
        
        if failed > 0:
            print("\nFailed pins:")
            for pin, result in results.items():
                if not result:
                    print(f"  GPIO {pin}")
        
        print("\nPin status details:")
        print("-"*50)
        print(f"{'Pin':>6} | {'Status':>10} | {'Test Result':>12}")
        print("-"*50)
        
        for pin in self.pins:
            status = "PASS" if results.get(pin, False) else "FAIL"
            state = "HIGH" if self.pin_states.get(pin, GPIO.LOW) else "LOW"
            print(f"{pin:>6} | {state:>10} | {status:>12}")
        
        print("="*70)
    
    def run_interactive(self) -> None:
        """
        Run an interactive test session where the user can test individual pins.
        """
        print("\n" + "="*70)
        print("INTERACTIVE TEST MODE")
        print("="*70)
        print("Commands:")
        print("  test <pin>     - Test a specific pin")
        print("  all            - Test all pins sequentially")
        print("  parallel       - Test all pins in parallel")
        print("  pattern <pin1> <pin2> ... - Test a custom pattern")
        print("  status         - Show current pin states")
        print("  help           - Show this help")
        print("  quit           - Exit interactive mode")
        print("="*70)
        
        while True:
            try:
                command = input("\n> ").strip().split()
                if not command:
                    continue
                
                cmd = command[0].lower()
                
                if cmd == 'quit' or cmd == 'exit':
                    break
                
                elif cmd == 'help':
                    print("Commands: test <pin>, all, parallel, pattern, status, help, quit")
                
                elif cmd == 'status':
                    print("\nCurrent GPIO states:")
                    for pin in self.pins:
                        state = "HIGH" if self.pin_states.get(pin, GPIO.LOW) else "LOW"
                        print(f"  GPIO {pin}: {state}")
                
                elif cmd == 'test' and len(command) > 1:
                    pin = int(command[1])
                    if pin in self.pins:
                        self.test_pin(pin)
                    else:
                        print(f" Pin {pin} is not in the test list")
                
                elif cmd == 'all':
                    results = self.test_all_pins()
                    self.generate_test_report(results)
                
                elif cmd == 'parallel':
                    self.test_pins_parallel(duration=1.0)
                
                elif cmd == 'pattern' and len(command) > 1:
                    pattern = [int(p) for p in command[1:] if int(p) in self.pins]
                    if pattern:
                        self.test_pattern(pattern)
                    else:
                        print(" No valid pins specified")
                
                else:
                    print(f" Unknown command: {cmd}")
                    print("Type 'help' for available commands")
                    
            except ValueError:
                print(" Invalid pin number")
            except KeyboardInterrupt:
                print("\nInterrupted by user")
                break
            except Exception as e:
                print(f" Error: {e}")


def main():
    """
    Main function to run the GPIO tester.
    """
    # Define pins to test (BCM numbering)
    pins_to_test = [2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17, 18, 19, 20, 21]
    
    # Create tester instance
    tester = GPIOTester(
        pins=pins_to_test,
        mode='BCM',
        test_duration=2.0
    )
    
    try:
        # Setup GPIO
        tester.setup()
        
        # Test all pins sequentially
        results = tester.test_all_pins()
        
        # Generate report
        tester.generate_test_report(results)
        
        # Ask user if they want to run interactive mode
        print("\n" + "="*70)
        response = input("Enter interactive mode? (y/n): ").strip().lower()
        
        if response in ['y', 'yes']:
            tester.run_interactive()
        
        # Test patterns example (uncomment to use)
        # print("\nRunning pattern test...")
        # pattern = [7, 11, 13, 21, 17, 8, 10, 12]  # Custom pattern
        # tester.test_pattern(pattern, duration=0.3)
        
    except KeyboardInterrupt:
        print("\n\n Test interrupted by user")
    except Exception as e:
        print(f"\n Unexpected error: {e}")
    finally:
        # Always cleanup
        tester.cleanup()
        print("\n GPIO testing complete")


if __name__ == "__main__":
    # Check if running on Raspberry Pi
    try:
        import RPi.GPIO as GPIO
        if hasattr(GPIO, 'RPI_INFO'):
            print(" Running on actual Raspberry Pi hardware")
        else:
            print(" Running in simulation mode (no GPIO hardware)")
    except (ImportError, RuntimeError):
        print(" Running in simulation mode (GPIO module not available)")
    
    main()