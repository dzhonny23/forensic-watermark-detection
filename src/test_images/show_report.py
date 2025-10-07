import pandas as pd

def show_report(csv_path="results/report.csv"):
    try:
        df = pd.read_csv(csv_path)
        print("\n Forensic Watermark Detection Report:\n")
        print(df.to_string(index=False))
    except FileNotFoundError:
        print(" Report file not found. Run the CLI first.")
    except Exception as e:
        print(f" Error reading report: {e}")

if __name__ == "__main__":
    show_report()

