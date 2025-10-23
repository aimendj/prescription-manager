#!/usr/bin/env python3
"""
Create a professional medical icon for the prescription application.
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_medical_icon():
    """Create a professional medical cross icon"""
    
    # Create a 256x256 image with transparent background
    size = 256
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Medical cross design
    cross_width = 40
    cross_height = 120
    center_x = size // 2
    center_y = size // 2
    
    # Background circle (light blue)
    circle_radius = 100
    draw.ellipse(
        [center_x - circle_radius, center_y - circle_radius, 
         center_x + circle_radius, center_y + circle_radius],
        fill=(240, 248, 255, 255),  # Light blue background
        outline=(0, 102, 204, 255)   # Dark blue border
    )
    
    # Medical cross (white)
    # Vertical bar
    draw.rectangle(
        [center_x - cross_width//2, center_y - cross_height//2,
         center_x + cross_width//2, center_y + cross_height//2],
        fill=(255, 255, 255, 255)
    )
    
    # Horizontal bar
    draw.rectangle(
        [center_x - cross_height//2, center_y - cross_width//2,
         center_x + cross_height//2, center_y + cross_width//2],
        fill=(255, 255, 255, 255)
    )
    
    # Add subtle shadow to cross
    shadow_offset = 2
    # Vertical shadow
    draw.rectangle(
        [center_x - cross_width//2 + shadow_offset, center_y - cross_height//2 + shadow_offset,
         center_x + cross_width//2 + shadow_offset, center_y + cross_height//2 + shadow_offset],
        fill=(0, 0, 0, 50)
    )
    # Horizontal shadow
    draw.rectangle(
        [center_x - cross_height//2 + shadow_offset, center_y - cross_width//2 + shadow_offset,
         center_x + cross_height//2 + shadow_offset, center_y + cross_width//2 + shadow_offset],
        fill=(0, 0, 0, 50)
    )
    
    # Redraw cross on top of shadow
    # Vertical bar
    draw.rectangle(
        [center_x - cross_width//2, center_y - cross_height//2,
         center_x + cross_width//2, center_y + cross_height//2],
        fill=(255, 255, 255, 255)
    )
    # Horizontal bar
    draw.rectangle(
        [center_x - cross_height//2, center_y - cross_width//2,
         center_x + cross_height//2, center_y + cross_width//2],
        fill=(255, 255, 255, 255)
    )
    
    return img

def create_icon_variants():
    """Create different sizes of the medical icon"""
    
    # Create the base icon
    base_icon = create_medical_icon()
    
    # Save as PNG (256x256)
    base_icon.save('icon.png', 'PNG')
    print("✓ Created icon.png (256x256)")
    
    # Create different sizes for different uses
    sizes = [16, 32, 48, 64, 128, 256]
    
    for size in sizes:
        resized = base_icon.resize((size, size), Image.Resampling.LANCZOS)
        resized.save(f'icon_{size}x{size}.png', 'PNG')
        print(f"✓ Created icon_{size}x{size}.png ({size}x{size})")
    
    # Create ICO file with multiple sizes
    try:
        # Create ICO with multiple sizes
        ico_sizes = [16, 32, 48, 64, 128, 256]
        ico_images = []
        
        for size in ico_sizes:
            resized = base_icon.resize((size, size), Image.Resampling.LANCZOS)
            ico_images.append(resized)
        
        # Save as ICO
        ico_images[0].save('icon.ico', format='ICO', sizes=[(img.width, img.height) for img in ico_images])
        print("✓ Created icon.ico with multiple sizes")
        
    except Exception as e:
        print(f"⚠ Could not create ICO file: {e}")
        # Fallback: create simple ICO
        base_icon.save('icon.ico', 'ICO')
        print("✓ Created simple icon.ico")

if __name__ == "__main__":
    print("Creating medical icon...")
    create_icon_variants()
    print("✅ Medical icon creation completed!")

