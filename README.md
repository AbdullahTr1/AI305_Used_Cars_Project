
# AI305 – Used Cars Price Prediction Project
## Project Overview
This project applies Machine Learning techniques to analyze and predict used car prices in Saudi Arabia.
The project covers data exploration, preprocessing, regression, classification, model evaluation, and deployment using Flask and Docker.
## Project Tasks
### Task 1 – Data Exploration and Cleaning
- Dataset inspection and statistical analysis.
- Handling missing and duplicate values.
- Data cleaning and preprocessing.
- Exploratory Data Analysis (EDA).
- Correlation and feature analysis.
### Task 2 – Regression
- Predicting used car prices.
- Training and comparing multiple regression models.
- Hyperparameter tuning.
- Evaluating models using MAE, MSE, RMSE, and R².
- Regression error analysis.
### Task 3 – Classification
- Predicting Gear Type.
- Predicting Negotiable status.
- Training and evaluating classification models.
- Using GridSearchCV for hyperparameter tuning.
- Comparing models using classification evaluation metrics.
- Confusion matrix and classification error analysis.
### Task 4 – Model Deployment
- Building a Flask REST API.
- Loading trained machine learning models.
- Creating prediction endpoints.
- Containerizing the application using Docker.
- Testing API endpoints.
## Project Structure
```text
AI305_Used_Cars_Project/
│
├── data/
├── models/
├── notebooks/
├── app.py
├── Dockerfile
├── requirements.txt
├── requirements-dev.txt
├── .dockerignore
└── .gitignore
```

## Technologies Used

- Python 3.12
- Pandas
- NumPy
- Scikit-learn
- SciPy
- Flask
- Joblib
- Matplotlib
- Seaborn
- Docker
## Installation and Setup
### 1. Clone the Repository
```bash
git clone https://github.com/AbdullahTr1/AI305_Used_Cars_Project.git
cd AI305_Used_Cars_Project
```
### 2. Create a Virtual Environment
```bash
python -m venv .venv
```
### 3. Activate the Environment
Windows PowerShell:
```powershell
.\.venv\Scripts\Activate.ps1
```
### 4. Install Dependencies
```bash
pip install -r requirements.txt
```
For running the Jupyter notebooks, install the development dependencies:

```bash
pip install -r requirements-dev.txt
```
## Running with Docker
### 1. Build the Docker Image

```bash
docker build -t ai305-used-cars .
```
### 2. Run the Container
```bash
docker run -d -p 127.0.0.1:5000:5000 --name ai305-container ai305-used-cars
```
### 3. Check the Container
```bash
docker ps
```
### 4. View Container Logs
```bash
docker logs ai305-container
```
## API Endpoints
The Flask application provides two prediction endpoints:
| Endpoint | Method | Description |
|---|---|---|
| /predict/price | POST | Predicts the used car price |
| /predict/gear | POST | Predicts the gear type |
Both endpoints accept JSON input and return prediction results.
### Example API Request
Price Prediction:
```json
{
  "Make": "Toyota",
  "Type": "Camry",
  "Year": 2020,
  "Origin": "Saudi",
  "Color": "White",
  "Options": "Full",
  "Engine_Size": 2.5,
  "Fuel_Type": ""Gas",
  "Gear_Type": "Automatic",
  "Mileage": 80000,
  "Region": "Riyadh"
}
```
Gear Type Prediction uses the same input features, excluding `Gear_Type`.
## Testing
The application was tested using PowerShell HTTP requests.
Both prediction endpoints returned successful HTTP 200 responses.
## Team Members
- Abdullah Mouner Trabulsi
- Riyadh Mohammed Alkurdi
## Course Information
**Course:** AI305 – Introduction to Machine Learning
**Semester:** Fall 2026
**University:** University of Prince Mugrin (UPM)
