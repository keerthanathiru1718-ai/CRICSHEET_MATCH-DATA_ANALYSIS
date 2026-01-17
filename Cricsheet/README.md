# 🏏 Cricsheet Match Analysis

Welcome to the **Cricsheet Match Analysis** project! This application transforms raw cricket data into meaningful insights through a combination of SQL databases, Python data processing, and an interactive Streamlit web interface.

## 🌟 Overview
In the past, accessing detailed cricket insights and interactive charts was a challenge. This project simplifies the process, allowing users to analyze player performances, team statistics, and match outcomes across various formats (**IPL, ODI, T20, and Test**) with ease.

## 🛠️ Technology Stack
- **Dashboard**: [Streamlit](https://streamlit.io/)
- **Data Analysis**: [Pandas](https://pandas.pydata.org/)
- **Visualizations**: [Plotly](https://plotly.com/), [Matplotlib](https://matplotlib.org/), [Seaborn](https://seaborn.pydata.org/)
- **Database**: MySQL
- **Data Source**: [Cricsheet](https://cricsheet.org/)

## 📂 Project Structure
- `main.py`: The entry point of the Streamlit application.
- `Pages/`: Contains the different views of the app:
  - `Table.py`: Interactive table view for raw and filtered match data.
  - `Query.py`: Interface for running custom SQL queries against the database.
  - `Visuals.py`: High-quality charts and visualizations for match trends.
- `setup_database.py`: Script to initialize the MySQL database and populate it with preprocessed data.
- `PreProcessed_General_Datasets/`: Cleaned datasets with match-level information.
- `PreProcessed_Innings_Datasets/`: Detailed ball-by-ball datasets for in-depth analysis.
- `Scripts/`: Jupyter notebooks used for initial data extraction and exploration.

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.8+
- MySQL Server installed and running.
- (Optional but recommended) A virtual environment.

### 2. Installation
Clone the repository and install the required dependencies:
```bash
pip install -r requirements.txt
```

### 3. Database Setup
Ensure your MySQL credentials in `setup_database.py` and `Pages/Query.py` match your local setup. Then run the setup script:
```bash
python setup_database.py
```

### 4. Running the Application
Launch the Streamlit dashboard:
```bash
streamlit run main.py
```

## 📊 Key Features
- **Independent Database Setup**: Robust scripts to handle large datasets and populate MySQL tables efficiently.
- **SQL Explorer**: Run nested and complex queries directly from the dashboard to pull specific insights.
- **Dynamic Visuals**: interactive bar charts, histograms, and trend lines for tosses, match winners, and batsman scores.
- **Auto-Repair Feature**: Integrated dependency check on the Visuals page to ensure all plotting libraries are correctly installed.

## 📈 Power BI Integration
The project also includes a `Cricsheet.pbix` file, providing a dedicated Power BI dashboard for an even more advanced analytical experience.

---
*Developed with ❤️ for Cricket Fans and Analysts.*
