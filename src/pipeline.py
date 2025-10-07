"""Basic analysis pipeline for Forensic Watermark Detection"""
import os
import csv
from pathlib import Path
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

def load_image(image_path):
    img = Image.open(image_path).convert('RGB')
    return np.array(img)

def detect_lsb(image):
    gray = np.dot(image[...,:3], [0.2989, 0.5870, 0.1140])
    lsb = (gray.astype(np.uint8) & 1).flatten()
    mean = np.mean(lsb)
    confidence = abs(mean - 0.5) * 2
    return confidence

def detect_dct(image):
    # Placeholder for DCT-based analysis
    return 0.1

def analyze_image(image_path, detectors=None, visualize=False):
    image = load_image(image_path)
    results = {'filename': os.path.basename(image_path)}

    if detectors is None or 'all' in detectors:
        detectors = ['lsb', 'dct']

    if 'lsb' in detectors:
        results['lsb_confidence'] = detect_lsb(image)
    if 'dct' in detectors:
        results['dct_confidence'] = detect_dct(image)

    confidences = [results.get('lsb_confidence', 0), results.get('dct_confidence', 0)]
    results['detected'] = max(confidences) > 0.2

    if visualize:
        plt.imshow(image)
        plt.title(f"Detected: {results['detected']}")
        out_dir = Path('results/visualizations')
        out_dir.mkdir(parents=True, exist_ok=True)
        plt.axis('off')
        plt.savefig(out_dir / f"{Path(image_path).stem}_viz.png", bbox_inches='tight')
        plt.close()

    return results

def analyze_directory(input_dir, output_csv, detectors=None, visualize=False):
    input_dir = Path(input_dir)
    results = []
    for file in input_dir.glob('*.*'):
        try:
            res = analyze_image(str(file), detectors=detectors, visualize=visualize)
            if res:  # добавим проверку
                results.append(res)
        except Exception as e:
            print(f'Error analyzing {file}: {e}')

    if not results:
        print(" No valid images were analyzed. Check the input folder path or image formats.")
        return []

    os.makedirs(os.path.dirname(output_csv), exist_ok=True)
    with open(output_csv, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    return results
