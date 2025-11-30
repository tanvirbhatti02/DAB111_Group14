# DAB111 Group Project – Group 14

## Project Title: Earthquake Data Web App

### Team Members
- Ankita Jain
- Tanveer Bhatti

### Course
DAB111 – Python

### Overview
In this project, we explored how to collect, organize, and display real-world data using Python. Our dataset includes recent global earthquake events sourced from the **USGS (United States Geological Survey) Earthquake Dataset**.  

We store this data in a SQLite database and make it accessible through a simple web interface built with Flask. Users can browse a sample of the data or search for earthquake events by location.

---

### Dataset Information
- **Source:** [USGS Earthquake Catalog](https://earthquake.usgs.gov/earthquakes/feed/v1.0/csv.php)
- **Columns used:**
  1. `time` – The date and time of each earthquake  
  2. `latitude` – Latitude of the earthquake epicenter  
  3. `longitude` – Longitude of the earthquake epicenter  
  4. `depth` – Depth in kilometers  
  5. `mag` – Magnitude of the earthquake  
  6. `place` – Location description of the event  

---

### How to run the app

- **Source:** Install python
- **Clone directory:** git clone https://github.com/ajain8161/DAB111_Group14.git
- **Open CMD:** Navigate to the website/ folder and run: py app.py
- **you should see:*** Running on http://127.0.0.1:5000
- **Open this on chrome


### Project Folder Layout
DAB111_GroupProject/
│
├── data_collection/ # Folder containing the raw dataset (CSV)
│ └── all_month.csv
│
├── data_processing/ # Jupyter Notebook for cleaning and inserting data into DB
│ └── process_data.ipynb
│
├── database/ # SQLite database
│ └── app.db
│
├── website/ # Flask web application
│ └── app.py
│
├── requirements.txt # Required Python packages
└── README.md # Project documentation
