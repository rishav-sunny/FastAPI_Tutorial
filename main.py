from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json

app = FastAPI()

class Patient(BaseModel):

    id : Annotated[str, Field(..., description="Enter Id of the patient", examples=["P001"])]
    name : Annotated[str, Field(..., description="Enter Patient Name ")]
    city : Annotated[str, Field(..., description="City where patient live")]
    age : Annotated[int, Field(..., gt=0, lt=120, description="Enter patient age")]
    gender : Annotated[Literal['male', 'female', 'others'],Field(..., description="Gender of the patient.")]
    height : Annotated[float, Field(gt=0, description="Height of the patient in mtrs")]
    weight : Annotated[float, Field(..., gt=0, description="Weight of the patient in kgs")]


    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str:
        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        elif self.bmi < 30:
            return 'Overweight'
        else:
            return 'Obese'

class Patient_Update(BaseModel):
    name : Annotated[Optional[str], Field(default = None)]
    city : Annotated[Optional[str], Field(default = None)]
    age : Annotated[Optional[int], Field(default = None, gt=0)]
    gender : Annotated[Optional[Literal['male', 'female', 'others']], Field(default = None)]
    height : Annotated[Optional[float], Field(default = None, gt=0)]
    weight : Annotated[Optional[float], Field(default = None, gt=0)]


def load_data():
    with open('patient.json', 'r') as f:
        data = json.load(f)

    return data

def save_data(data):
    with open('patient.json', 'w') as f:
        json.dump(data, f)

@app.get("/")
def hello():
    return {"message": "Patient Management System"}

@app.get("/about")
def about():
    return {"message": "We are developing a Patient Managment System for Amrita Hospital"}

@app.get("/view")
def view():
    data = load_data()
    return data


@app.get('/patient/{patient_id}')
def view_patient(patient_id : str = Path(..., description= 'ID of the Patient', examples=['P001'])):
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail="Patient Not Found! ")

@app.get('/sort')
def sort_patient(sort_by : str = Query(..., description= 'Sort patient based on height, weight, bmi'), order : str = Query('asc', desctiption ='Sort by order asc or desc order')):

    valid_fields = ['height', 'weight', 'bmi']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f'Invalid field select from {valid_fields}')
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail='Invalid order select form asc or desc')
    
    data = load_data()

    sort_order = True if order== 'desc' else False

    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by , 0), reverse=sort_order)

    return sorted_data

@app.post('/create')
def create_patient(patient : Patient):

    #load the existing data
    data = load_data()

    #check if patient id already exists
    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient id already exists! Use another Patient id.')

    #new patient then add it to the database
    data[patient.id] = patient.model_dump(exclude=['id'])

    # save into json file
    save_data(data)

    return JSONResponse(status_code=201, content={'message':'Patient created successfully.'})


@app.put('/edit')
def update_patient(patient_id: str, patient_update : Patient_Update):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code = 404, detail = 'Patient data not found!')
    
    existing_patient_info = data[patient_id]

    updated_patient_info = patient_update.model_dump(exclude_unset = True)

    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value

    #existing_patient_info -> pydantic object -> update bmi + verdict
    existing_patient_info['id'] =  patient_id
    patient_pydantic_object = Patient(**existing_patient_info) 

    #pydantic object -> dict 
    existing_patient_info = patient_pydantic_object.model_dump(exclude = 'id')

    # add this dist to data
    data[patient_id] = existing_patient_info

    # save data
    save_data(data)

    return JSONResponse(status_code = 200, content = {'message' : 'Patient data updated successfully'})


#To Delete the Patient Data

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id : str):

    #load the data
    data = load_data()

    #check the valid id
    if patient_id not in data:
        raise HTTPException(status_code= 404, detail='Patient Id not found')
    
    del data[patient_id]

    save_data(data)

    return JSONResponse(status_code=200, content={'message': 'Patient data deleted sucessfully'})