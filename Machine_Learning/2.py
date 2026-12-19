# ===== Supervised Q2: Iris Classification and Model Evaluation =====

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)

# 1. Import Iris dataset
iris_data = load_iris()

input_data = iris_data.data
output_data = iris_data.target

# 2. Divide dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    input_data,
    output_data,
    test_size=0.20,
    stratify=output_data,
    random_state=42
)

print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)

# 3. Initialize classification algorithms
classifiers = [
    ("Random Forest", RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )),
    ("SVM", SVC(
        kernel='rbf',
        random_state=42
    )),
    ("KNN", KNeighborsClassifier(
        n_neighbors=5
    ))
]

# 4. Fit models and evaluate their performance
performance = []

figure, plot_axes = plt.subplots(1, 3, figsize=(15, 4))

for index, (model_name, classifier) in enumerate(classifiers):

    # Train the classifier
    classifier.fit(X_train, y_train)

    # Generate predictions
    predictions = classifier.predict(X_test)

    # Calculate evaluation scores
    acc = accuracy_score(y_test, predictions)
    prec = precision_score(y_test, predictions, average='macro')
    rec = recall_score(y_test, predictions, average='macro')
    f1 = f1_score(y_test, predictions, average='macro')

    performance.append({
        'Model': model_name,
        'Accuracy': acc,
        'Precision': prec,
        'Recall': rec,
        'F1-Score': f1
    })

    # Generate confusion matrix
    matrix = confusion_matrix(y_test, predictions)

    print(f"\n{model_name} Confusion Matrix:")
    print(matrix)

    # Display confusion matrix
    display = ConfusionMatrixDisplay(
        confusion_matrix=matrix,
        display_labels=iris_data.target_names
    )

    display.plot(
        ax=plot_axes[index],
        cmap='Blues',
        colorbar=False
    )

    plot_axes[index].set_title(model_name)

# Show all confusion matrices
plt.tight_layout()
plt.show()

# 5. Compare classification models
comparison = pd.DataFrame(performance)

comparison.set_index('Model', inplace=True)
comparison = comparison.round(4)

print("\n=== Model Performance Comparison ===")
print(comparison)

# Identify the best performing model
top_model = comparison['F1-Score'].idxmax()

print("\nBest Model Based on F1-Score:", top_model)
