# Netflix Content Analysis

## 📌 Project Overview

This project analyzes the Netflix titles dataset to answer the question: **What type of content is growing on Netflix?**  
We examine the growth of Movies vs. TV Shows over the years and identify which genres have experienced the highest increase in releases. The analysis is performed entirely with **Pandas** and **NumPy** in Python, using **VS Code** and **Git** for version control.

## 📁 Dataset

- **Source:** [Netflix Movies and TV Shows](https://www.kaggle.com/datasets/paramvir705/netflix-dataset) (Kaggle)
- **Description:** The dataset contains information about movies and TV shows available on Netflix, including title, director, cast, country, date added, release year, rating, duration, listed genres, and description.


## 🛠️ Tools Used

- Python 3
- Pandas – data manipulation and analysis
- NumPy – numerical operations (standard deviation)
- VS Code – development environment
- Git – version control

## 📊 Steps Performed

1. **Data Cleaning**  
   - Filled missing values in `director`, `cast`, `date_added`, and `rating` with `"Unknown"` to preserve rows.  
   - Converted `date_added` to datetime and extracted `year_added`.

2. **Exploratory Analysis**  
   - Grouped by `year_added` and `type` to count yearly additions of Movies and TV Shows.  
   - Split the `listed_in` column (comma‑separated genres) into individual genres and used `.explode()` to create one row per genre per title.

3. **Genre Velocity (Volatility)**  
   - Counted releases per genre per year.  
   - Computed the **standard deviation** of yearly counts for each genre to measure volatility. High volatility often indicates rapid growth.

4. **Reporting**  
   - Summarized key findings in a plain‑text report (`analysis.txt`).

## 📈 Key Findings

- **Overall Growth** – Netflix’s content library expanded exponentially, especially after 2015.  
- **Movies vs. TV Shows** – Both types grew, but TV Shows grew at a much faster relative rate (35× increase from 2015 to 2020 vs. 23× for Movies).  
- **Top Growing Genres** – The most volatile (and fastest‑growing) genres are:  
  - International Movies  
  - Dramas  
  - Comedies  
  - International TV Shows  
  - Action & Adventure  
- The rise of *International TV Shows* aligns with Netflix’s global expansion strategy.

## 📁 Repository Structure
netflix-content-analysis/
│
├── .gitignore
├── LICENSE
├── README.md
├── analysis.py # Python script with full analysis
├── analysis.txt # Detailed textual report
├── analysis_data.txt # Additional output / intermediate data
└── netflix_titles.csv # Dataset (optional – you can also link to source)
