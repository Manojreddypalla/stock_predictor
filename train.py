# train.py
from src.data_processor import load_and_process_data
from src.model_handler import train_evaluate_and_save

def main():
    """Runs the full data processing and model training pipeline."""
    print("--- Starting Pipeline ---")
    
    # Step 1: Process all data and create features
    X, y = load_and_process_data()
    
    # Step 2: Train the model using the processed data
    train_evaluate_and_save(X, y)
    
    print("--- Pipeline Complete. Model saved. ---")

if __name__ == '__main__':
    main()