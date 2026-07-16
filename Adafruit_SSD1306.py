"""
OLED Display Scrolling Text Module
---------------------------------
This module displays the system's IP address as scrolling text on an SSD1306 OLED display.
It uses the Adafruit SSD1306 library for display control and PIL for image rendering.
"""

import math
import time
import socket
from subprocess import check_output

import Adafruit_SSD1306
from PIL import Image, ImageFont, ImageDraw


def get_ip_address(ifname: str) -> str:
    """
    Get the IP address of a specific network interface.
    
    Args:
        ifname (str): The network interface name (e.g., 'eth0', 'wlan0')
    
    Returns:
        str: The IP address of the specified interface
    
    Note:
        Currently this function is incomplete as it only creates a socket
        without returning any value. Consider implementing proper IP retrieval.
    """
    # Create a socket for network communication
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    # TODO: Implement proper IP address retrieval for the specified interface
    return ""


def main():
    """
    Main function to initialize the OLED display and run the scrolling text animation.
    
    The function:
    1. Initializes the SSD1306 128x32 OLED display
    2. Creates a blank image for drawing
    3. Retrieves the system's IP address
    4. Animates the IP text scrolling across the display
    5. Handles the animation loop until interrupted
    """
    
    # Display Configuration
    RST     = None  # Reset pin (None for hardware reset)
    disp    = Adafruit_SSD1306.SSD1306_128_32(rst=RST)
    disp.begin()
    
    # Display dimensions
    width   = disp.width   # 128 pixels
    height  = disp.height  # 32 pixels
    
    # Clear the display
    disp.clear()
    disp.display()
    
    # Create image buffer with 1-bit color mode ('1')
    image   = Image.new('1', (width, height))
    
    # Load default font for text rendering
    font    = ImageFont.load_default()
    
    # Create drawing context for the image
    draw    = ImageDraw.Draw(image)
    
    # Get the system's IP address as a string
    # Using check_output to run 'hostname -I' command
    text    = str(check_output(['hostname', '-I']))
    
    # Calculate the total width of the text
    maxwidth, _ = draw.textsize(text, font=font)
    
    # Animation parameters
    amplitude   = height / 4      # Vertical oscillation amplitude
    offset      = height / 2 - 4     # Vertical offset to center the text
    velocity    = -2               # Pixels per frame (negative = left movement)
    startpos    = width            # Starting position (right edge)
    
    print('Press Ctrl-C to quit.')
    pos         = startpos
    
    # Main animation loop
    while True:
        # Clear the drawing surface
        draw.rectangle((0, 0, width, height), outline=0, fill=0)
        
        # Current horizontal position for text rendering
        x = pos
        
        # Render each character of the text
        for char in text:
            # Stop rendering if character goes beyond right edge
            if x > width:
                break
            
            # Skip characters that are completely off the left edge
            if x < -10:
                char_width, _ = draw.textsize(char, font=font)
                x += char_width
                continue
            
            # Calculate vertical position with sine wave oscillation
            # math.floor ensures integer pixel position
            y = offset + math.floor(amplitude)
            
            # Draw the character at calculated position
            draw.text((x, y), char, font=font, fill=255)
            
            # Advance horizontal position by character width
            char_width, _ = draw.textsize(char, font=font)
            x += char_width
        
        # Update the display with the rendered image
        disp.image(image)
        disp.display()
        
        # Move text position for next frame
        pos += velocity
        
        # Reset position when text completely scrolls off the left edge
        if pos < -maxwidth:
            pos = startpos
        
        # Control animation speed (10 frames per second)
        time.sleep(0.1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Graceful exit on Ctrl-C
        print("\nProgram terminated by user")
    except Exception as e:
        print(f"An error occurred: {e}")