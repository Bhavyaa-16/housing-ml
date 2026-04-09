from data_gathering import load_data
from preprocessing import preprocess_data
from eda import perform_eda
from feature_engineering import feature_engineering
from train import train_model
from evaluate import evaluate_model

def main():
    df = load_data()
    df = preprocess_data(df)
    perform_eda(df)
    df = feature_engineering(df)

    model, X_test, y_test = train_model(df)
    evaluate_model(model, X_test, y_test)

if __name__ == "__main__":
    main()