# 🦠 CORD-19 Data Explorer

This project is a simple interactive dashboard to explore COVID-19 research papers from the CORD-19 dataset.

## Dataset
- **Source:** [CORD-19 Research Challenge - Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)  
- **File Used:** `metadata.csv`  
- Contains: paper titles, abstracts, publication dates, authors, journals, and sources.

## Features
- Filter publications by year
- View the number of publications per year
- See the top journals publishing COVID-19 research
- Word cloud of common words in paper titles
- Distribution of papers by source
- Preview sample of the dataset

## Application Preview

For a full preview of the Streamlit app, check out the PDF below:

 [Download App Preview (PDF)](Docs/app_preview1.pdf ,Docs\app_preview2.pdf )

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Vimutai/Frameworks_Assignment.git
cd Frameworks_Assignment
Create and activate a virtual environment:

bash
Copy code
python -m venv venv
.\venv\Scripts\activate   # Windows
# or source venv/bin/activate  # macOS/Linux
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Run the Streamlit app:

bash
Copy code
streamlit run app.py
Usage
Use the sidebar to select a year range.

Visualizations and word cloud will update based on your selection.

Scroll down to see a sample of the dataset.

Analysis Highlights
Publication Years: Most COVID-19 papers were published between 2020 and 2022, with a peak in 2021.

Top Journals: The top 3 journals publishing the most COVID-19 research are:

The Lancet

Nature

BMJ (British Medical Journal)

Common Keywords in Titles: Frequently appearing words include: “covid”, “infection”, “virus”, “patients”, “disease”.

Top Sources: The majority of papers come from:

PMC (PubMed Central)

Elsevier

WHO

Reflection
Learned how to load and clean a large real-world dataset.

Practiced data visualization with matplotlib and seaborn.

Built a functional interactive app using Streamlit.

Challenges included handling missing data, memory issues with WordCloud, and overlapping axes on charts.

Author
Vivian Mutai