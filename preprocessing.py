def preprocess_data(df):
    # Handle missing values
    df['Age'].fillna(df['Age'].mean(), inplace=True)
    df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)

    # Encode categorical
    df = pd.get_dummies(df, columns=['Sex', 'Embarked'], drop_first=True)

    df['Fare'].fillna(df['Fare'].mean(), inplace=True)

# Drop unnecessary columns
df.drop(['Cabin'], axis=1, inplace=True)

    

    return df
