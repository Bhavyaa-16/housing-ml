def feature_engineering(df):
    df['FamilySize'] = df['SibSp'] + df['Parch']
    return df