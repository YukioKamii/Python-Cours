from PIL import Image
from pathlib import Path

def convert_to_black_and_white(input_path, output_path=None, threshold=128, mode='binary'):
    """
    Convert a colored image to black & white.

    Parameters:
    - input_path: str or Path to the input image.
    - output_path: optional str or Path to save the result. If None, saves next to input with suffix.
    - threshold: int 0-255 used only in 'binary' mode to threshold grayscale values.
    - mode: 'binary' for pure black & white (thresholding), or 'grayscale' for shades of gray.

    Returns:
    - Path to the saved output image (Path object).
    """
    input_path = Path(input_path)
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    img = Image.open(input_path).convert('L')  # convert to grayscale first

    if mode == 'binary':
        # threshold to pure black/white
        bw = img.point(lambda p: 255 if p > threshold else 0).convert('1')  # '1' is 1-bit image
    elif mode == 'grayscale':
        bw = img  # keep grayscale
    else:
        raise ValueError("mode must be 'binary' or 'grayscale'")

    if output_path is None:
        output_path = input_path.with_name(input_path.stem + '_bw' + input_path.suffix)
    output_path = Path(output_path)
    # For '1' mode, save as PNG to avoid palette issues, but respect provided extension if given.
    save_kwargs = {}
    if bw.mode == '1' and output_path.suffix.lower() not in ('.png', '.bmp'):
        output_path = output_path.with_suffix('.png')

    bw.save(output_path)
    return output_path

if __name__ == '__main__':
    # Example usage:
    # result = convert_to_black_and_white("color.jpg", mode='binary', threshold=128)
    # print("Saved:", result)
    pass

convert_to_black_and_white("C:\\Users\\guaca\\Documents\\Cours N4\\Python\\remise à niveau\\ferrari c16.jpg", mode='grayscale', threshold=128)