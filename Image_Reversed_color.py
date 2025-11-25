import cv2
import numpy as np

def custom_colorize_gray(image_path, output_path=None):
    
    gray = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if gray is None:
        raise ValueError(f"Impossible de charger l'image : {image_path}")

    
    gray_norm = gray.astype(np.float32) / 255.0  # 0 = noir, 1 = blanc

    
    h = np.zeros_like(gray_norm, dtype=np.float32)
    s = np.ones_like(gray_norm, dtype=np.float32) * 255.0
    v = gray.astype(np.float32)  

    
    h = (1.0 - gray_norm) * 120.0  # 0..120

    
    hsv = np.zeros((gray.shape[0], gray.shape[1], 3), dtype=np.float32)
    hsv[:, :, 0] = h                # Hue
    hsv[:, :, 1] = s                # Saturation
    hsv[:, :, 2] = v                # Value (luminance)

    hsv_uint8 = hsv.astype(np.uint8)
    colored = cv2.cvtColor(hsv_uint8, cv2.COLOR_HSV2BGR)

    if output_path is not None:
        cv2.imwrite(output_path, colored)

    return colored



custom_colorize_gray("ferrari c16_bw.jpg", "ferrari_c16_custom_color.png")
