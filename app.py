from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Literal, Annotated
import pickle
import pandas as pd

#import the model 
with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

app = FastAPI()

tier_1_cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"]
tier_2_cities = [
    "Jaipur", "Chandigarh", "Indore", "Lucknow", "Patna", "Ranchi", "Visakhapatnam", "Coimbatore",
    "Bhopal", "Nagpur", "Vadodara", "Surat", "Rajkot", "Jodhpur", "Raipur", "Amritsar", "Varanasi",
    "Agra", "Dehradun", "Mysore", "Jabalpur", "Guwahati", "Thiruvananthapuram", "Ludhiana", "Nashik",
    "Allahabad", "Udaipur", "Aurangabad", "Hubli", "Belgaum", "Salem", "Vijayawada", "Tiruchirappalli",
    "Bhavnagar", "Gwalior", "Dhanbad", "Bareilly", "Aligarh", "Gaya", "Kozhikode", "Warangal",
    "Kolhapur", "Bilaspur", "Jalandhar", "Noida", "Guntur", "Asansol", "Siliguri"
]

#Pydantic model to validate the input data

class UserInput(BaseModel):

    age : Annotated[int, Field(..., gt=0, lt = 120,  description= 'Enter your Age')]
    weight : Annotated[float, Field(..., gt=0,  description= 'Enter your Weight in KG')]
    height : Annotated[float, Field(..., gt=0,  description= 'Enter your Height in CM')]
    income_lpa : Annotated[float, Field(..., gt=0,  description= 'Enter your Annual Income')]
    smoker : Annotated[bool, Field(...,  description= 'Are you a smoker - Yes ? NO')]
    city : Annotated[str, Field(...,  description= 'Enter your City where you live')]
    occupation : Annotated[Literal['retired','freelancer','student','government_job',
    'business_owner','unemployed','private_job'], Field(...,  description= 'Choose your occupation')]

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height**2)
    
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return 'high'
        elif self.smoker or self.bmi > 27:
            return 'medium'
        else:
            return 'low'
        
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return 'young'
        elif self.age < 45:
            return 'adult'
        elif self.age < 60:
            return 'middle_aged'
        else:
            return 'senior'
        
    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3
        
@app.post('/predict')
def predict_model(data : UserInput):

    input_df = pd.DataFrame([{
        'bmi' : data.bmi,
        'age_group' : data.age_group,
        'lifestyle_risk' : data.lifestyle_risk,
        'city_tier' : data.city_tier,
        'income_lpa' : data.income_lpa,
        'occupation' : data.occupation
    }])

    prediction = model.predict(input_df)[0]
    #probabilities = model.predict_proba(input_df)[0]
    # class_labels = model.classes_.tolist()

    # class_probabilities = {label: round(float(prob), 4) for label, prob in zip(class_labels, probabilities)}
    # confidence = round(float(max(probabilities)), 4)

    return JSONResponse(status_code=200, content={
        "response": {
            "predicted_category": prediction
            # "confidence": confidence,
            # "class_probabilities": class_probabilities
        }
    })