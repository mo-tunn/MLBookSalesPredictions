# Book Sales Prediction Model

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.68+-green.svg)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1.0+-orange.svg)
![Selenium](https://img.shields.io/badge/Selenium-4.0+-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**Book Sales Quantity Prediction System using Gradient Boosting Regressor**

*Machine learning-based book sales predictions using Kitapyurdu.com data*

</div>

---

## Project Overview

This project is a comprehensive system that predicts book sales quantities using machine learning algorithms on book data collected through web scraping from **Kitapyurdu.com**. The project encompasses data collection, processing, model training, and web API deployment processes, providing an end-to-end solution.

<div align="center">

*Book Sales Prediction Model - Project Overview*

</div>

### Key Features

- **Web Scraping**: Data collection of 1497+ books using Selenium
- **Data Processing**: Multiple dataset versions and preprocessing
- **Model Comparison**: Performance analysis with 10 different ML algorithms
- **API Deployment**: RESTful web service with FastAPI
- **Modern Frontend**: Responsive HTML/CSS/JS interface
- **Visualization**: Comprehensive analysis and result graphics

---

## Dataset Characteristics

### Collected Data
- **Book Information**: Name, author, publisher, category
- **Physical Properties**: Page count, dimensions, paper type
- **Sales Metrics**: Total sales quantity, price information
- **User Interaction**: Ratings, comments, favorite counts
- **Reading Status**: "To Read", "Reading", "Read" counts

### Dataset Versions
```
datasetVersions/
├── kitapyurdu_dataset_original.csv          # Raw data
├── kitapyurdu_dataset_v1.csv               # First processed version
├── kitapyurdu_dataset_v2.csv               # Improved version
├── kitapyurdu_dataset_v3.csv               # Optimized version
├── kitapyurdu_dataset_v4Final.csv          # Version with all features
├── kitapyurdu_dataset_v4-nokagitcinsiFinal.csv  # FINAL MODEL (32 features)
└── kitapyurdu_dataset_v4-noyayinevinokategorinokagitcinsiFinal.csv
```

---

## Project Structure

```
MLKitapSatisTahmini/
├── scraping/                    # Web scraping module
│   ├── scraping.py                  # Main scraping code
│   ├── chromedriver.exe            # Chrome driver
│   └── requirements.txt            # Scraping dependencies
│
├── datasetVersions/             # Dataset versions
│   └── *.csv                       # Different processed datasets
│
├── MLTraining/                  # Machine learning training
│   ├── comparing10algorithm.py     # 10 algorithm comparison
│   └── visualResults-*/            # Model performance graphics
│
├── MLDeploymentAPI/            # API deployment
│   ├── main.py                     # FastAPI main file
│   ├── train_model.py              # Model training script
│   ├── index.html                  # Frontend interface
│   ├── gbr_model.joblib            # Trained model
│   ├── scaler.joblib               # Data normalization scaler
│   └── model_features.json         # Model feature list
│
├── visualization_v2*/          # Data visualizations
│   ├── correlation_heatmap.png     # Correlation matrix
│   ├── pair_plot.png              # Pair plot analysis
│   └── *_before_after_*.png       # Before/after processing comparisons
│
├── images/                      # Project images
│   ├── book.png                   # Project logo
│   ├── frontend.png               # Frontend screenshot
│   ├── scraping1.png              # Scraping process
│   └── terminalapi.png            # API terminal output
│
└── docandsteps.ipynb           # Detailed analysis notebook
```

---

## Machine Learning Analysis

### Model Performance Graphics

<div align="center">

![Model Comparison R²](MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_r_squared.png)
*Model Comparison by R² Scores*

![Model Comparison RMSE](MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_rmse.png)
*Model Comparison by RMSE Values*

![Model Comparison MAE](MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_mae.png)
*Model Comparison by MAE Values*

![Model Comparison Adjusted R²](MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_adj._r_squared.png)
*Model Comparison by Adjusted R² Scores*

![Model Comparison Training Time](MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_eğitim_süresi_sn.png)
*Model Comparison by Training Times*

</div>

---

## Installation and Running

### Requirements

```bash
# Python 3.8+ required
pip install pandas scikit-learn fastapi uvicorn selenium beautifulsoup4 matplotlib seaborn joblib
```

### 1. Web Scraping (Data Collection)

```bash
cd scraping/
pip install -r requirements.txt
python scraping.py
```

<div align="center">

![Scraping Process 1](images/scraping1.png)
*Web scraping process - Page navigation*

![Scraping Process 2](images/scraping2.png)
*Web scraping process - Data extraction*

![First Data](images/firstdata.png)
*Initial dataset after scraping*

</div>

### 2. Model Training

```bash
cd MLTraining/
python comparing10algorithm.py
```

### 3. API Deployment

```bash
cd MLDeploymentAPI/
python train_model.py  # Model training
uvicorn main:app --reload  # Start API
```

<div align="center">

![Terminal API](images/terminalapi.png)
*API running in terminal*

</div>

After API starts:
- **Frontend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Features Endpoint**: http://localhost:8000/features

---

## Frontend Interface

<div align="center">

![Frontend Screenshot](images/frontend.png)
*Modern and user-friendly web interface*

</div>

### Features
- **Responsive Design**: Mobile and desktop compatible
- **Dynamic Form**: Automatic feature loading from API
- **Sample Data**: One-click form filling
- **Real-time Prediction**: Instant result display
- **Modern UI**: Poppins font and gradient colors

---

## Data Visualizations

### Correlation Analysis
<div align="center">

![Correlation Heatmap](visualization_v2/correlation_heatmap.png)
*Correlation matrix between variables*

</div>

### Data Distributions
<div align="center">

![Pair Plot](visualization_v2/pair_plot.png)
*Relationship analysis between variables*

</div>

### Before/After Processing Comparison
<div align="center">

![Before After Comparison](visualization_v2/Toplam%20Satılma%20Sayısı_before_histogram.png)
*Distribution before data cleaning*

![After Processing](visualization_v2/Toplam%20Satılma%20Sayısı_after_histogram.png)
*Distribution after data cleaning*

![Before Boxplot](visualization_v2/Toplam%20Satılma%20Sayısı_before_boxplot.png)
*Boxplot before outlier treatment*

![After Boxplot](visualization_v2/Toplam%20Satılma%20Sayısı_after_boxplot.png)
*Boxplot after outlier treatment*

</div>

**For more detailed visualizations, see:**
- [`visualization_v2/`](visualization_v2/) - Complete dataset visualizations (54 files)
- [`visualization_v2-nokagitcinsi/`](visualization_v2-nokagitcinsi/) - Visualizations without paper type feature (54 files)
- [`visualization_v2-noyayinevinokategorinokagitcinsi/`](visualization_v2-noyayinevinokategorinokagitcinsi/) - Minimal feature visualizations (52 files)

---

## API Usage

### Endpoints

#### 1. Feature List
```http
GET /features
```

#### 2. Make Prediction
```http
POST /predict
Content-Type: application/json

{
  "features": {
    "Favorilere Ekleyen Kişi Sayısı": 5000,
    "Okuyacağım olarak işaretlenmiş sayısı": 3000,
    "Okudum olarak işaretlenmiş sayısı": 2500,
    "Liste Fiyatı": 150.0,
    "Sayfa Sayısı": 420,
    "Toplam Yorum Sayısı": 1100,
    "Puan": 4.6,
    "Oy_Sayisi": 1300,
    "Yayin_Yili": 2021,
    "En": 13.5,
    "Boy": 21.0,
    "Yazar_Kitap_Sayisi": 5,
    "Kagit_Cinsi_Kitap_Kagidi_Mi": 1,
    "Yayınevi_PEGASUS YAYINLARI": 1,
    "Ana_Kategori_Edebiyat": 1
  }
}
```

### Example Response
```json
{
  "tahmin_edilen_satis": 1234
}
```

---

## Technical Details

### Data Preprocessing
- **Outlier Detection**: Outlier detection using IQR method
- **Normalization**: Scaling between 0-1 using MinMaxScaler
- **Feature Engineering**: One-hot encoding of categorical variables
- **Data Cleaning**: Missing value and inconsistency cleaning

### Model Selection
- **Best Performance**: Gradient Boosting Regressor
- **Cross-Validation**: Validation with 5-fold CV
- **Hyperparameter Tuning**: Optimization with grid search
- **Feature Importance**: Feature importance analysis

### Deployment
- **Framework**: FastAPI (fast and modern)
- **Model Serialization**: Model saving with Joblib
- **Scaler Persistence**: Data normalization continuity
- **Error Handling**: Comprehensive error management

---

## Results and Evaluation

### Model Performance
The final model achieved excellent performance metrics as shown in the visualization graphics above. The Gradient Boosting Regressor was selected as the best performing algorithm.

### Business Value
- **Publisher Strategy**: Book investment decisions
- **Inventory Management**: Stock optimization
- **Marketing**: Targeted campaign planning
- **Pricing**: Dynamic pricing strategies

---

## Project Stages and Process

This project encompasses a comprehensive end-to-end machine learning process. Here are the detailed stages:

### 1. Data Source Determination and Problem Definition
- **Data Source**: Kitapyurdu.com website
- **Problem**: Predicting book sales quantities (Supervised Regression)
- **Goal**: Supporting book investment decisions for authors and publishers
- **Data Size**: 1497 book records, 18 features

### 2. Web Scraping and Data Collection
- **Technology**: Selenium WebDriver + BeautifulSoup
- **Strategy**: Scanning 15 pages with pagination
- **Collected Data**:
  - Book information (name, author, publisher, category)
  - Physical properties (page count, dimensions, paper type)
  - Sales metrics (total sales, price)
  - User interaction (ratings, comments, favorite counts)
  - Reading status (to read, reading, read)

### 3. Data Preprocessing and Feature Engineering

#### 3.1 Basic Data Cleaning
- **Missing Data Analysis**: Missing data detection between 0.13% - 62.93%
- **Data Type Conversion**: Converting from string to numeric
- **Format Standardization**: Price, date, dimension formats

#### 3.2 Feature Engineering
- **Rating Parsing**: "5 / 5 (42 votes)" → `Rating` + `Vote_Count`
- **Category Extraction**: Main category from hierarchical categories
- **Date Processing**: Only year information from full date
- **Dimension Parsing**: "13.5 x 21 cm" → `Width` + `Height`
- **Author Popularity**: `Author_Book_Count` feature

#### 3.3 Categorical Data Management
- **Low Cardinality**: Label/One-Hot Encoding
- **High Cardinality**: Frequency grouping (top 10 + "Other")
- **Binary Conversion**: Paper type → 0/1 system

### 4. Dataset Versioning
4 different dataset versions were created throughout the project:

| Version | Feature Count | Description |
|---------|---------------|-------------|
| **v1** | 48 | All categorical data included |
| **v2** | 33 | Paper type binary, author popularity |
| **v2-nokagitcinsi** | 32 | Paper type completely removed |
| **v2-noyayinevinokategorinokagitcinsi** | 13 | Only numerical features |
| **v4Final** | 33 | All features with normalization |
| **v4-nokagitcinsiFinal** | **32** | **FINAL MODEL - Paper type removed** |

### 5. Outlier Detection and Cleaning
- **Method**: IQR (Interquartile Range) analysis
- **Strategy**: Capping (clamping) - pulling to boundary values instead of deletion
- **Visualization**: Before/After histograms and boxplots
- **Result**: 1000+ outliers detected and processed

<div align="center">

![Outlier Detection](visualization_v2/Toplam%20Satılma%20Sayısı_before_boxplot.png)
*Outlier detection using boxplot analysis*

![Outlier Treatment](visualization_v2/Toplam%20Satılma%20Sayısı_after_boxplot.png)
*Data after outlier capping treatment*

![Distribution Before](visualization_v2/Toplam%20Satılma%20Sayısı_before_histogram.png)
*Distribution before outlier treatment*

![Distribution After](visualization_v2/Toplam%20Satılma%20Sayısı_after_histogram.png)
*Distribution after outlier treatment*

</div>

### 6. Model Training and Comparison
- **Algorithms**: 10 different ML algorithms tested
- **Metrics**: R², RMSE, MAE, Adjusted R², training time
- **Best Model**: Gradient Boosting Regressor
- **Cross-Validation**: Validation with 5-fold CV

<div align="center">

![Model Performance R²](MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_r_squared.png)
*Model performance comparison by R² scores*

![Model Performance RMSE](MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_rmse.png)
*Model performance comparison by RMSE values*

![Model Performance MAE](MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_mae.png)
*Model performance comparison by MAE values*

![Model Performance Adjusted R²](MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_adj._r_squared.png)
*Model performance comparison by Adjusted R² scores*

![Model Training Time](MLTraining/visualResults-v4nokagitcinsiFinal/model_comparison_eğitim_süresi_sn.png)
*Model training time comparison*

</div>

### 7. Model Deployment
- **API Framework**: FastAPI
- **Model Serialization**: Saving with Joblib
- **Frontend**: Modern HTML/CSS/JS interface
- **Features**: Dynamic form, sample data, real-time prediction

<div align="center">

![API Terminal](images/terminalapi.png)
*FastAPI server running in terminal*

![Frontend Interface](images/frontend.png)
*Modern web interface for predictions*

</div>

### 8. Visualization and Analysis
- **Correlation Analysis**: Variable relationships with heatmap
- **Distribution Analysis**: Histograms and boxplots
- **Model Performance**: Comparison graphics
- **Data Quality**: Before/After visualizations

<div align="center">

![Correlation Analysis](visualization_v2/correlation_heatmap.png)
*Correlation matrix showing variable relationships*

![Pair Plot Analysis](visualization_v2/pair_plot.png)
*Pair plot analysis of key variables*

![Price Distribution](visualization_v2/Liste%20Fiyatı_before_histogram.png)
*Price distribution analysis*

![Rating Distribution](visualization_v2/Puan_before_histogram.png)
*Rating distribution analysis*

</div>

**Complete visualization collections:**
- [`visualization_v2/`](visualization_v2/) - Full dataset analysis (54 visualization files)
- [`visualization_v2-nokagitcinsi/`](visualization_v2-nokagitcinsi/) - Analysis without paper type (54 files)
- [`visualization_v2-noyayinevinokategorinokagitcinsi/`](visualization_v2-noyayinevinokategorinokagitcinsi/) - Minimal features analysis (52 files)
- [`MLTraining/visualResults-v4Final/`](MLTraining/visualResults-v4Final/) - Model performance comparisons (5 files)
- [`MLTraining/visualResults-v4nokagitcinsiFinal/`](MLTraining/visualResults-v4nokagitcinsiFinal/) - Final model performance (5 files)

---

## Developer

**Metehan Kızılcık** 

- Email: [metekizilcik@gmail.com](mailto:metekizilcik@gmail.com)
- LinkedIn: [Metehan Kızılcık](https://www.linkedin.com/in/metehan-kizilcik-a5b262267/)
- GitHub: [@metehan-kizilcik](https://github.com/mo-tunn)

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## Acknowledgments

- **Kitapyurdu.com** - For providing the data source
- **Scikit-learn** - Machine learning library
- **FastAPI** - Modern web framework
- **Selenium** - Web scraping tools
- **Matplotlib/Seaborn** - Visualization libraries

---

<div align="center">

### If you liked the project, don't forget to give it a star!

**Made by Metehan Kızılcık**

</div>
