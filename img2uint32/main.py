from PIL import Image
import os

def png_to_uint32(image_path):
    with Image.open(image_path) as img:
        img = img.convert("RGB")
        width, height = img.size
  
        pixel_values = []

        for y in range(height):
            for x in range(width):
                r, g, b = img.getpixel((x, y))
                uint32_value = (r << 16) | (g << 8) | b
                pixel_values.append(uint32_value)

        return pixel_values


def save_pixel_data_to_file(output_path, all_pixel_data):
    with open(output_path, "w") as file:
        file.write("{\n")
        for filename, pixel_data in all_pixel_data.items():
            # file.write(f"// {filename}\n")
            file.write("{")
            for i, value in enumerate(pixel_data):
                file.write(f"0x{value:06X}")
                if i < len(pixel_data) - 1:
                    file.write(",")
            file.write("},\n")
        file.write("}\n")


def process_images(input_dir, output_file):
    if not os.path.exists(input_dir):
        print(f"Input directory {input_dir} does not exist.")
        return

    all_pixel_data = {}

    # Sort the files
    sorted_files = sorted(f for f in os.listdir(input_dir) if f.lower().endswith(".png"))

    for filename in sorted_files:
        image_path = os.path.join(input_dir, filename)
        pixel_data = png_to_uint32(image_path)
        
        # Store pixel data with filename as key
        all_pixel_data[filename] = pixel_data

    # Save all pixel data into a single file
    save_pixel_data_to_file(output_file, all_pixel_data)
    print(f"All pixel data saved to {output_file}")


# Usage example
input_directory = "./input"
output_file = "./output/pixel_data.txt"
process_images(input_directory, output_file)