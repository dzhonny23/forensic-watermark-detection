#!/usr/bin/env python3
"""CLI interface for Forensic Watermark Detection Tool"""
import argparse
from pathlib import Path
from src.pipeline import analyze_image, analyze_directory


def main():
    parser = argparse.ArgumentParser(description="Forensic Watermark Detection CLI")
    parser.add_argument('--input', required=True, help='Input file or directory path')
    parser.add_argument('--output', default='results/report.csv', help='Output CSV report file')
    parser.add_argument('--detectors', default='all', help='Detectors to use (comma separated or "all")')
    parser.add_argument('--visualize', action='store_true', help='Generate visualization of detections')

    args = parser.parse_args()
    input_path = Path(args.input)

    if input_path.is_file():
        results = analyze_image(str(input_path), detectors=args.detectors.split(','), visualize=args.visualize)
        print(results)
    elif input_path.is_dir():
        analyze_directory(str(input_path), args.output, detectors=args.detectors.split(','), visualize=args.visualize)
        print(f'Report saved to {args.output}')
    else:
        print('Error: invalid input path')

if __name__ == '__main__':
    main()