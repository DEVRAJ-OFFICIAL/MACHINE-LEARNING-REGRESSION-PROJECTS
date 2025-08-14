#  importing Libraries 

import numpy as np
import pandas as pd
import joblib
import streamlit as st


# Importing a Model

model = joblib.load('model.pkl')



# making a GUI


st.title('MACHINE LEARNING MODEL')
st.header('CONCRETE CEMENT MIXTURE PREDICTION')


# making a  Inputs 

st.header('cement_composition_mixture')
cement_composition_mixture = st.number_input('Note :- ' , min_value=102.0 , max_value=540.0 , step=10.0 )



st.header('blast_furnace_slag_mixture')
blast_furnace_slag_mixture = st.number_input('Note :- ' , min_value=0.0 , max_value=359.0 , step=10.0 )



st.header('fly_ash_mixture')
fly_ash_mixture = st.number_input('Note :- ' , min_value=0.0 , max_value=200.0 , step=10.0 )



st.header('water_mixture')
water_mixture = st.number_input('Note :- ' , min_value=121.0 , max_value=247.0 , step=10.0 )



st.header('Superplasticizer_mixture')
Superplasticizer_mixture = st.number_input('Note :- ' , min_value=0.0 , max_value=32.0 , step=1.0 )



st.header('Coarse_Aggregate_mixture')
Coarse_Aggregate_mixture = st.number_input('Note :- ' , min_value=801.0 , max_value=1145.0 , step=10.0 )




st.header('fine_aggregate_mixture')
fine_aggregate_mixture = st.number_input('Note :- ' , min_value=594.0 , max_value=992.0 , step=10.0 )




st.header('age_in_days')
age_in_days = st.number_input('Note :- ' , min_value=1.0 , max_value=365.0 , step=10.0 )





input_data = pd.DataFrame([{
    'cement_composition_mixture' :cement_composition_mixture , 
    'blast_furnace_slag_mixture' : blast_furnace_slag_mixture , 
    'fly_ash_mixture' :fly_ash_mixture , 
    'water_mixture' : water_mixture , 
    'Superplasticizer_mixture'   :  Superplasticizer_mixture  , 
    'Coarse_Aggregate_mixture' : Coarse_Aggregate_mixture , 
    'fine_aggregate_mixture' : fine_aggregate_mixture , 
    'age_in_days' : age_in_days
}])


if st.button('Predict'):
    
    predict = model.predict(input_data)[0]

    final = np.round(predict , 2)

    st.success(f'The Cement Concrete is **{final}**')