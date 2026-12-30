# Telecom Customer Churn Prediction
## Project Overview
This project uses machine learning to predict whether a telecom customer is likely to leave the service (churn).The goal is to identify customers at risk of churning so that telecom companies can take proactive retention measures.
## Dataset
- **Dataset:** Iranian Churn Dataset
- **Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/563/iranian+churn+dataset)
- **Records:** 3,150
- **Original features:** 13 input features and 1 target column
- **Target:** Churn (1 = Churn, 0 = No Churn)
## Technologies Used
- Python
- Google Colab
- Pandas and NumPy
- Matplotlib and Seaborn
- Scikit-learn
- Streamlit
- Joblib
- GitHub
## Project Workflow
1. Data loading and understanding
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. Outlier analysis
5. Feature engineering
6. Feature selection
7. Model training and comparison
8. Hyperparameter tuning
9. Model evaluation
10. Model deployment using Streamlit
## Feature Engineering
The following features were created to improve model performance:
- Seconds per Call
- Calls per Month
- SMS per Month
- Failure Rate
## Machine Learning Models
Three machine learning algorithms were compared:
- Logistic Regression
- Random Forest
- Gradient Boosting
Gradient Boosting was selected based on its cross-validation Precision-Recall AUC performance.
### Cross-Validation Results
| Model | Precision | Recall | F1-score | ROC-AUC | PR-AUC |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.464 | 0.883 | 0.606 | 0.929 | 0.756 |
| Random Forest | 0.890 | 0.773 | 0.827 | 0.985 | 0.923 |
| Gradient Boosting | 0.875 | 0.901 | 0.887 | 0.990 | 0.953 |
## Final Model Evaluation
The selected Gradient Boosting model achieved the following results on the test set using a decision threshold of 0.49:
| Metric | Score |
|---|---:|
| Precision | 0.907 |
| Recall | 0.951 |
| F1-score | 0.929 |
| ROC-AUC | 0.995 |
| PR-AUC | 0.977 |
**Confusion Matrix:**
| | Predicted Stay | Predicted Churn |
|---|---:|---:|
| Actual Stay | 525 | 8 |
| Actual Churn | 4 | 78 |
The test set was examined during model development, so these results should be considered exploratory rather than an independent final evaluation.
## Key Insights
- Customer complaints were strongly associated with churn.
- Customers with lower usage activity showed higher churn rates.
- Usage-related features were important for identifying potential churn.
- Feature engineering improved cross-validation PR-AUC from 0.9460 to 0.9533.
## Deployment
A Streamlit application was developed to allow users to enter customer information and receive a churn prediction.
Run the application locally:
```bash
pip install -r requirements.txt
streamlit run app.py
```
## Project Files
- `Telecom_Customer_Churn_Prediction.ipynb` – Complete analysis and model development.
- `app.py` – Streamlit application.
- `features.py` – Feature engineering functions.
- `telecom_churn_model.joblib` – Saved trained model and prediction threshold.
## Business Recommendations
- Resolve customer complaints promptly.
- Monitor declining customer usage.
- Offer suitable plans and personalized services.
- Identify high-risk customers and conduct proactive retention campaigns.
## Limitations
- The dataset does not contain a unique customer identifier.
- The findings represent associations and do not establish causation.
- The test data was used during development and is not an untouched final validation set.
## Conclusion
This project demonstrates how machine learning can help identify telecom customers at risk of churn. The selected Gradient Boosting model and Streamlit application provide a foundation for data-driven customer retention strategies.
