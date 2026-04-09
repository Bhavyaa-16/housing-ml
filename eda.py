import matplotlib.pyplot as plt

def perform_eda(df):
    df['Survived'].value_counts().plot(kind='bar')
    plt.title("Survival Count")
    plt.show()
    df['Age'].hist()
plt.title("Age Distribution")
plt.show()