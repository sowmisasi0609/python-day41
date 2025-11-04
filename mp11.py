# mp11.py
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# ------------- Helper: create sample images if folder is empty -------------
def create_sample_images(folder, count=5):
    folder_path = Path(folder)
    folder_path.mkdir(parents=True, exist_ok=True)

    existing = [p for p in folder_path.iterdir() if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".gif")]
    if len(existing) >= count:
        return  # Enough images already present

    print(f"Creating {count} sample images in '{folder}' (for demo)...")
    for i in range(1, count + 1):
        img = Image.new("RGB", (640, 360), color=(20 * i % 255, 40 * i % 255, 60 * i % 255))
        draw = ImageDraw.Draw(img)
        text = f"Sample Image {i}"
        # Try to draw text; font may be system dependent. We'll use default font.
        draw.text((20, 150), text, fill="white")
        img_path = folder_path / f"sample_{i}.png"
        img.save(img_path)
    print("Sample images created.\n")


# ------------- Generator: lazy load image file paths -------------
def lazy_load_images(folder_path):
    """
    Lazily yields image file paths from the folder in sorted order.
    Yields one path at a time so caller can open/display it on demand.
    """
    supported = (".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff")
    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        raise FileNotFoundError(f"Folder not found: {folder}")

    files = sorted([p for p in folder.iterdir() if p.suffix.lower() in supported])
    if not files:
        raise FileNotFoundError(f"No image files found in: {folder}")

    for path in files:
        yield path  # yield Path object (file path only)


# ------------- Main: display images one-by-one -------------
def main():
    folder = "images"  # change this to your images folder if needed

    # (Optional) Create demo images if folder empty - remove this in production
    create_sample_images(folder, count=5)

    try:
        image_stream = lazy_load_images(folder)
    except FileNotFoundError as e:
        print(e)
        return

    print("Lazy Image Viewer — press Enter to view next image, or type 'exit' and Enter to quit.\n")

    for img_path in image_stream:
        print(f"🖼️ Displaying: {img_path.name}")
        # Open and show only when needed
        with Image.open(img_path) as img:
            img.show()  # opens default image viewer (platform dependent)

        user_input = input("Press Enter to view next image, or type 'exit' to quit: ").strip().lower()
        if user_input == "exit":
            print("Exiting viewer.")
            break
    else:
        print("\n✅ All images displayed.")

if __name__ == "__main__":
    main()
