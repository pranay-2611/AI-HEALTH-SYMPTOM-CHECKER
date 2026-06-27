import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def create_charts(dataset_path):
    data = pd.read_csv(dataset_path)

    if not os.path.exists("reports"):
        os.makedirs("reports")

    chart_paths = []

    # Clean symptoms properly
    data["symptoms"] = data["symptoms"].fillna("").str.lower()

    all_symptoms = []

    for symptoms in data["symptoms"]:
        symptom_list = [s.strip() for s in symptoms.split(",")]
        all_symptoms.extend(symptom_list)

    symptom_series = pd.Series(all_symptoms)
    symptom_count = symptom_series.value_counts().head(10)

    # Chart 1: Accurate symptom frequency
    plt.figure(figsize=(10, 5))
    symptom_count.plot(kind="bar")
    plt.title("Top 10 Most Common Symptoms")
    plt.xlabel("Symptoms")
    plt.ylabel("Frequency")
    plt.xticks(rotation=45)
    plt.tight_layout()
    path1 = "reports/symptom_frequency.png"
    plt.savefig(path1)
    plt.close()
    chart_paths.append(path1)

    # Chart 2: Disease distribution
    disease_count = data["disease"].value_counts()

    plt.figure(figsize=(10, 5))
    disease_count.plot(kind="bar")
    plt.title("Disease Distribution in Dataset")
    plt.xlabel("Disease")
    plt.ylabel("Number of Records")
    plt.xticks(rotation=45)
    plt.tight_layout()
    path2 = "reports/disease_distribution.png"
    plt.savefig(path2)
    plt.close()
    chart_paths.append(path2)

    # Chart 3: Number of symptoms per disease
    data["symptom_count"] = data["symptoms"].apply(
        lambda x: len([s.strip() for s in x.split(",") if s.strip()])
    )

    plt.figure(figsize=(10, 5))
    sns.barplot(x="disease", y="symptom_count", data=data)
    plt.title("Number of Symptoms per Disease")
    plt.xlabel("Disease")
    plt.ylabel("Symptom Count")
    plt.xticks(rotation=45)
    plt.tight_layout()
    path3 = "reports/symptoms_per_disease.png"
    plt.savefig(path3)
    plt.close()
    chart_paths.append(path3)

    return chart_paths