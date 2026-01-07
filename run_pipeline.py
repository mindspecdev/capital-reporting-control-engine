from src.extractor import DataExtractor
from src.reconciler import ReconEngine
import yaml

def main():
    with open("config/settings.yaml", "r") as f:
        config = yaml.safe_load(f)
    
    # Example flow
    # 1. Extract -> 2. Validate -> 3. Reconcile -> 4. Report
    print(f"Executing {config['pipeline_settings']['project_name']}...")

if __name__ == "__main__":
    main()