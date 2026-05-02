SMART AGRICULTURE CROP RECOMMENDATION SYSTEM

An AI-powered smart agriculture web application that recommends the most suitable crop based on soil nutrients and environmental conditions. The system also provides profit estimation and alternative crop suggestions using machine learning.


OVERVIEW

This project uses Machine Learning (Random Forest) to help farmers and agricultural planners make data-driven crop selection decisions.

Based on soil composition and environmental conditions, the system predicts:
- Optimal crop for cultivation
- Estimated profit based on land area
- Other suitable crops with confidence scores


FEATURES

1. Crop Recommendation
- Predicts the most suitable crop using:
  Nitrogen (N), Phosphorus (P), Potassium (K)
  Temperature, Humidity, pH, Rainfall
- High accuracy (~99%)

2. Visual Crop Display
- Displays crop image based on prediction
- Improves user understanding

3. Profit Estimation
- User inputs land area (in acres)
- Calculates:
  Total yield
  Revenue
  Profit

4. Alternative Crop Suggestions
- Uses model probabilities (predict_proba)
- Shows top 5 suitable crops

5. Data Visualization
- Displays bar graph of crop suitability


MACHINE LEARNING MODEL

Algorithm: Random Forest Classifier
Type: Supervised Learning
Dataset: Crop Recommendation Dataset
Accuracy: ~99%
Features Used:
- N, P, K
- Temperature
- Humidity
- pH
- Rainfall


PROFIT CALCULATION

Profit is estimated using:

Profit = (Yield × Price × Area) − Cost

Where:
- Yield = crop production per acre (kg)
- Price = market price per kg (₹)
- Cost = cultivation cost

Note:
Currently uses predefined values.
Can be improved using real-time market data.


TECH STACK

- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Matplotlib


PROJECT STRUCTURE

smart-agriculture-app/

app.py                → Main application
crop_model.pkl        → Trained model
requirements.txt      → Dependencies
README.txt            → Documentation


INSTALLATION

1. Clone repository

git clone https://github.com/your-username/smart-agriculture-app.git
cd smart-agriculture-app

2. Install dependencies

pip install -r requirements.txt

3. Run application

python -m streamlit run app.py


DEPLOYMENT

The application is deployed using Streamlit Cloud and accessible via a web browser.


FUTURE IMPROVEMENTS

- Real-time weather API integration
- Live market price integration
- Fertilizer recommendation system
- Mobile-friendly UI
- Advanced yield prediction


SAMPLE INPUT

N = 90
P = 40
K = 40
Temperature = 25°C
Humidity = 80%
pH = 6.5
Rainfall = 200 mm


AUTHOR

Developed as part of an AI-based Smart Agriculture project.


LICENSE

This project is for educational and demonstration purposes.


If you found this project useful, consider giving it a star!