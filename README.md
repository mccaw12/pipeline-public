#Project Title — Data Science & Engineering Workflow

### Overview
This project demonstrates a full data science and engineering workflow, involving downloading data using an API, putting
it a data lake (Minio), cleaning data, and making a db for later querying in a data warehouse (Datagrip). Then using the
information gained from this process to create new features and inform a basic predictive model using a 
RandomForestRegressor. Predicting trip duration within 5+- mins accuracy given the general area and the time of day
It highlights skills in **data cleaning, feature engineering, data analysis, and machine learning**

---

### Project Structure

---

### Features
- Modular **data pipeline** — ingestion (MinIO) → cleaning & DB creation → modeling & prediction
- **Data Analysis** import created db file into datagrep to import it into datagrip for analysus
- **Feature engineering** to inform a predictive a machine learning task
- **Machine learning model** RandomForestRegressor trained and evaluated  
 

---
### Pipeline Overview
The project follows a modular data pipeline:
1. **Ingestion (`miniodatasetupload.py`)** — Collects raw data and stores it in MinIO (S3-compatible storage).  
2. **Cleaning & Database Creation (`datacleaner.py`)** — Loads raw data from MinIO, cleans and transforms it, then writes structured data into a relational database *DataGrip*.  
3. **Modeling (`durationprediction.py`)** — Trains and evaluates predictive models using features engineered from the database.
### Tech Stack
| Category | Tools / Libraries | Description |
|-----------|-------------------|--------------|
| **Languages** | Python 3.x, SQL | Core programming and database query languages |
| **Data Ingestion & Storage** | MinIO (`minio`), SQLite (`sqlite3`), SQLAlchemy | Ingest and store data; MinIO as S3-compatible object storage, SQLite as lightweight local database |
| **Data Processing** | pandas, io, os | Data cleaning, manipulation, and I/O operations |
| **Data Access** | Socrata (`sodapy`), python-dotenv | Fetch open datasets via APIs and manage credentials securely through environment variables |
| **Machine Learning** | scikit-learn (`RandomForestRegressor`, `train_test_split`) | Model training, evaluation, and feature handling |
| **Evaluation Metrics** | scikit-learn (`mean_absolute_error`, `r2_score`) | Model performance measurement using regression metrics |
---

### How It Works
The project follows a modular data pipeline, broken down into clear stages:

1. **Data Collection / Ingestion (`miniodatasetupload.py`)**  
   - Fetch raw datasets from NYO Open Data API (via `sodapy`).  
   - Store the raw data in **MinIO** (S3-compatible object storage) as a data lake.  

2. **Initial Data Loading**  
   - Load raw data from MinIO into memory using `pandas`

3. **Data Cleaning & Transformation (`datacleaner.py`)**  
   - Handle missing values, duplicates, and invalid records.  
   - Normalize formats and standardize column types.  
   
4. **Database Creation**  
   - Store cleaned and structured data into a relational database (SQLite).  
   - Query and inspect the database using **DataGrip**.  

5. **Feature Preparation for Modeling**  
   - Select relevant features for predictive modeling.  
   - Drive new columns for downstream modeling (basic feature engineering).
   - Split datasets into training and testing sets (`train_test_split`).  

6. **Model Training & Evaluation (`durationprediction.py`)**  
   - Train predictive models (e.g., `RandomForestRegressor`).  
   - Evaluate model performance using `mean_absolute_error` and `r2_score`.  
   - Save trained model artifacts for future use or analysis.  

7. **Insights & Output**  
   - Summarize model metrics and predictions.  

---

### Summary & Results
- The machine had to predict the taxi trip duration given:
Hour of day
Day of the week
Area code
General pickup location
General drop-off location


- Mean Absolute Error: 5.26 minutes
- R² Score: 0.381
- A reasonable result that Demonstrates proficiency in **data engineering**, **analysis**, and **ML modeling**  

---

### Next Steps
- **Enhance visualization:** Incorporate `matplotlib` to communicate trends and model insights in addition to the predictive model.  
- **Expand modeling scope:** Develop an **optimization-focused model** (e.g., cost minimization, resource allocation) to demonstrate broader analytical capabilities beyond regression-based prediction.

---

### License
Open source under the [MIT License](LICENSE).  
