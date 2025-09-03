# 📱 Google Play Store — Reviews & Apps EDA (Streamlit)

An interactive **Streamlit** app to explore Google Play Store datasets:
- **Apps metadata** (e.g., `googleplaystore.csv`)
- **User reviews** (e.g., `googleplaystore_user_reviews.csv`)

This project also includes the original Jupyter notebook for reference.

---

## ✨ Features
- Upload any CSV → app auto-detects whether it's an *apps* or *reviews* dataset.
- Data cleaning helpers:
  - `Installs`, `Price`, and `Size` converted into numeric fields
- Exploratory Data Analysis (EDA):
  - Missing values summary
  - Numeric distributions (histogram, boxplot)
  - Categorical summaries
- **Apps-specific insights:**
  - Top categories by app count
  - Rating vs Installs scatterplot
  - Paid apps price distribution
- **Reviews-specific insights:**
  - Sample reviews preview
  - Optional VADER sentiment analysis (compound scores + histogram)

---

## 🏁 Quickstart

```bash
# 1) Clone repo
git clone https://github.com/<your-username>/playstore-analytics.git
cd playstore-analytics

# 2) Create environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# 3) Install dependencies
pip install -r requirements.txt

# 4) Run the app
streamlit run app.py

📂 Repository Structure
.
├── app.py                 # Streamlit app
├── requirements.txt       # Dependencies
├── README.md              # Project info
├── LICENSE                # MIT License
├── .gitignore
├── data/
│   └── .gitkeep
├── notebooks/
│   └── google play store review.ipynb
├── src/
│   └── utils.py           # Helper functions
└── screenshots/           # (Optional screenshots)

🚀 Deployment (Streamlit Cloud)

Push repo to GitHub.

Go to Streamlit Community Cloud
.

Create new app → set Main file path = app.py.

📜 License

This project is licensed under the MIT License.
You are free to use, modify, and distribute it with attribution.

👨‍💻 Author

Developed by Mudavath Akshay ✨
Feel free to connect on LinkedIn
 or fork this repo!

Images
<img width="1916" height="909" alt="Screenshot 2025-08-22 212452" src="https://github.com/user-attachments/assets/c8c59391-77b9-4e78-a489-1b956a55ca3f" />
<img width="1517" height="903" alt="Screenshot 2025-08-22 212521" src="https://github.com/user-attachments/assets/576f643b-d836-42c4-b91c-86f128721bb9" />


