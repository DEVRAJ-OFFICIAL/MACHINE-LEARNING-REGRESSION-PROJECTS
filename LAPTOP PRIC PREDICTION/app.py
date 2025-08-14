import numpy as np
import pandas as pd
import streamlit as st
import joblib


# Importing Model

model = joblib.load('model.pkl')


# Making GUI

st.title('MACHINE LEARNING MODEL')

st.divider()

st.header('LAPTOP PRICE PREDICTION')

st.divider()


# Now making a Inputs 


st.header('Brand')
Brand  = st.selectbox('Note :- Select A Brand' , ['Dell' , 'Asus' , 'Acer' , 'Lenovo' , 'HP'])




st.header('Processor_Speed')
Processor_Speed = st.number_input('Note :- Select Your Processor_Speed' , min_value=1.0  , max_value=5.0 , step=0.2  )




st.header('RAM_Size')
RAM_Size  = st.selectbox('Note :- Select A RAM_Size' , [4 , 8, 16 , 32])





st.header('Storage_Capacity')
Storage_Capacity  = st.selectbox('Note :- Select A Storage_Capacity in GB' , [256 , 512, 1000 ])




 
st.header('Screen_Size')
Screen_Size = st.number_input('Note :- Select Your Screen_Size' , min_value=11.0  , max_value=18.0 , step=1.1  )




st.header('Weight')
Weight = st.number_input('Note :- Select Your Weight' , min_value=1.0  , max_value=6.0 , step=1.5  )



# Now making DataFrame


input_data = pd.DataFrame([{
    'Brand' :Brand ,
    'Processor_Speed' :Processor_Speed ,
    'RAM_Size' :RAM_Size ,
    'Storage_Capacity' :Storage_Capacity ,
    'Screen_Size' :Screen_Size , 
    'Weight' :Weight
}])


# For a Dollar 

if st.button('Predict in Dollar'):

    st.balloons()

    predict = model.predict(input_data)[0]

    Prediction = np.round(predict , 2)

    st.success(f'As per Details the Price of your Laptop is **{Prediction} $**')


st.divider()

# For Indian INR 

if st.button('Predict in a INR'):

    st.balloons()

    predict = model.predict(input_data)[0]

    Prediction = np.round(predict , 2)

    Indian_Rs = Prediction * 85.49

    indian = np.round(Indian_Rs,2)


    st.success(f'As Per the Details Fill the Price of Your Laptop is **{indian} ₹** ')