Clinical Stroke Prediction & Pattern Discovery
---
A Comparative Study of Supervised & Unsupervised Learning 
<br><br>

📌 Project Overview

> This project develops a robust diagnostic framework for predicting stroke likelihood using a complex 
  clinical dataset. The study bridges the gap between supervised predictive modeling and unsupervised 
  pattern discovery, identifying not only high-risk individuals but also the underlying physiological 
  archetypes that define risk groups.

> A critical constraint of this research was clinical authenticity: data was analyzed in its raw, 
  imbalanced state — eschewing synthetic balancing (SMOTE) — to ensure models reflect real-world medical 
  challenges. 
<br><br>


🚀 Key Technical Insights
* The Supervised Winner: the Random Forest model emerged as the superior predictor with an AUC
  of 0.8683. It demonstrated higher stability across cross-validation folds compared to the
  Neural Network, largely due to strategic class-weighting and ensemble-based variance reduction.
* Recall-Centric Evaluation: given the clinical context, the evaluation primary focus was shifted
  to recall to minimize false negatives, ensuring that at-risk patients are correctly identified.
* Unsupervised Insights: to validate the unsupervised findings, a "consensus of K" approach was
  utilized. By cross-referencing K-Modes, AGNES, and DBSCAN, the research identified a stable
  cluster convergence between K = 9 and K = 12. This matrix highlights the robust patient
  archetypes discovered, proving that risk factors compound in predictable, non-linear clusters
  rather than acting as isolated variables. <br><br>
  <img width="773" height="941" alt="Unsupervised_comparison" src="https://github.com/user-attachments/assets/6a2f3f52-6d97-4c74-a143-260103e27aff" />
<br><br>


🛠️ Tech Stack
* Language: Python
* Libraries:
  * Data Manipulation: Pandas, NumPy
  * Modeling: Scikit-learn, TensorFlow
  * Clustering: K-Modes (categorical), AGNES (hierarchical), DBSCAN (density-based)
  * Evaluation: ROC/AUC, Confusion Matrix, Recall-focus
  * Visualization: Matplotlib, Seaborn
* Environment: Linux (Crostini) on ChromeOS / VS Code
<br><br>


📊 Methodology
* Exploratory Data Analysis: visualization of health parameters and their non-linear
   relationships with stroke incidence.
* Unsupervised Clustering: implementation of the "Elbow Method" to find the optimal number of
   clusters for categorical clinical data.
* Stratified Cross-Validation: used to ensure model reliability across the imbalanced dataset.
* Supervised Benchmarking: head-to-head comparison of six algorithms:
  * Decision Tree
  * Naive Bayes
  * Random Forest (Winner)
  * K-Nearest Neighbors 
  * Logistic Regression
  * Neural Networks
  <br><br>
  <img width="773" height="668" alt="Supervised_ROC_comparison" src="https://github.com/user-attachments/assets/1ae9c0e0-a46e-4a90-b770-181891663b01" />
<br>


📁 Repository Structure
* stroke_risk_prediction.ipynb: the complete end-to-end analysis and code.
* healthcare-dataset-stroke-data.csv: the clinical dataset used for training and testing.
* best_model.keras: saved weights for the top-performing model for immediate inference.
* .gitignore: configured to exclude heavy virtual environments and unrelated scripts.
<br><br>


👨‍💻 About the Author
> Elior Vorozhishev
  Computer Science & Data Science student at The Open University of Israel
  Technical focus on algorithmic optimization, predictive modeling, and strategic data synthesis. 
  Passionate about transforming complex clinical datasets into reliable diagnostic tools.

<br><br>

Note: this project was engineered as a professional portfolio piece to demonstrate a complete 
  end-to-end Data Science workflow — from raw data ingestion and exploratory analysis to model 
  deployment and clinical synthesis. It highlights the ability to deliver actionable insights within
  the constraints of real-world, imbalanced medical datasets.
