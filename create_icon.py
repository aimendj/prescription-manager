#!/usr/bin/env python3
"""
Create a medical cross icon for the application
"""

from PIL import Image, ImageDraw
import os

def create_medical_icon():
    """Create a medical cross icon"""
    # Create a 64x64 image with transparent background
    size = 64
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw a medical cross
    # Blue background circle
    margin = 8
    draw.ellipse([margin, margin, size-margin, size-margin], fill=(0, 102, 204, 255))  # Blue
    
    # White cross
    cross_width = 8
    center = size // 2
    
    # Vertical line
    draw.rectangle([
        center - cross_width//2, 
        center - size//3, 
        center + cross_width//2, 
        center + size//3
    ], fill=(255, 255, 255, 255))
    
    # Horizontal line
    draw.rectangle([
        center - size//3, 
        center - cross_width//2, 
        center + size//3, 
        center + cross_width//2
    ], fill=(255, 255, 255, 255))
    
    # Save as ICO file for Windows
    img.save('icon.ico', format='ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    print("✓ Created icon.ico")
    
    # Save as PNG for macOS
    img.save('icon.png', format='PNG')
    print("✓ Created icon.png")
    
    return 'icon.ico', 'icon.png'

if __name__ == "__main__":
    create_medical_icon()

