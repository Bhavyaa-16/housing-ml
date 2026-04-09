def preprocess_data(df):
    # Handle missing values
    df['Age'].fillna(df['Age'].mean(), inplace=True)
    df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)

    # Encode categorical
    df = pd.get_dummies(df, columns=['Sex', 'Embarked'], drop_first=True)

    return df