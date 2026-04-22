import subprocess
import time

def retrain():
    print("Starting retraining pipeline...")

    # Step 1: prepare data
    print("Preparing training data...")
    subprocess.run(["python", "src/training/prepare_training_data.py"])

    time.sleep(1)

    # Step 2: train model
    print("Training new model version...")
    subprocess.run(["python", "src/training/train_model.py"])

    print("Retraining complete!")


if __name__ == "__main__":
    retrain()