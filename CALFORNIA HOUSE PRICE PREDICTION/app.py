import numpy as np
import pandas as pd
import joblib 
import streamlit as st


#  importing a Model

model = joblib.load('model.pkl')


# Making a GUI

st.title('MACHINE LEARNING MODEL')
st.header('CALFORNIA HOUSE PRICE PREDICTION')


# making Inputs 

st.header('longitude')
longitude= st.number_input('Note :- longitude ' ,  min_value= -124.3  ,  max_value= 114.3   , step=-1.0  )



st.header('latitude')
latitude= st.number_input('Note :- latitude ' ,  min_value= 30.0  ,  max_value= 45.3   , step=1.0  )




st.header('housing_median_age')
housing_median_age= st.number_input('Note :- housing_median_age ' ,  min_value= 1 ,  max_value= 52   , step=1 )




st.header('total_rooms')
total_rooms= st.number_input('Note :- total_rooms ' ,  min_value= 2.0 ,  max_value= 39320.0   , step=1.0  )




st.header('total_bedrooms')
total_bedrooms= st.number_input('Note :- total_bedrooms ' ,  min_value= 1.0 ,  max_value= 7000.0   , step=10.0  )




st.header('population')
population= st.number_input('Note :- population ' ,  min_value= 1.0 ,  max_value= 35682.0   , step=10.0  )




st.header('households')
households= st.number_input('Note :- households ' ,  min_value= 1.0 ,  max_value= 7000.0   , step=10.0  )




st.header('median_income')
median_income= st.number_input('Note :- median_income ' ,  min_value= 0.0 ,  max_value= 20.0   , step=1.0  )




st.header('ocean_proximity')
ocean_proximity= st.selectbox('Note :- ocean_proximity ' , ['1H_OCEAN' , 'INLAND'  , 'NEAR_OCEAN' , 'NEAR_BAY'  ,'ISLAND'  ]  )



#  Making a DataFrame

input_data = pd.DataFrame([{
    'longitude'  :longitude ,
    'latitude' : latitude , 
    'housing_median_age'  :housing_median_age , 
    'total_rooms'  :total_rooms , 
    'total_bedrooms'  :total_bedrooms ,
    'population' : population , 
    'households' : households ,  
    'median_income'  :median_income , 
    'ocean_proximity' : ocean_proximity
}])



# Making a Prediction Button

if st.button('Predict'):

    predict = model.predict(input_data)[0]

    final = np.round(predict)

    result = st.write(f'The Price of a House in a Claforina is **{final}** ')