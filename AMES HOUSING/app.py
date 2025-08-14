#  Importing a Model 

import pandas as pd
import streamlit as st
import numpy as np
import joblib 


# Importing a Model 

model = joblib.load('model.pkl')


# Importing a GUI

st.title('MACHINE LEARNING REGRESSION')
st.header('AMES HOUSING DATA')



# Making a Inputs

st.header('Fireplaces')
Fireplaces =st.selectbox('Note :- ' , [0 , 1 , 2 , 3 , 4])



st.header('Overall_Qual')
Overall_Qual =st.selectbox('Note :- ' , [1 , 2 , 3,4 ,5,6,7,8,9,10  ])



st.header('Year_Built')
Year_Built = st.number_input('Note :- ' ,min_value= 1872 , max_value=2010 ,step = 100 )



st.header('Year_Remod_Add')
Year_Remod_Add = st.number_input('Note :- ' ,min_value= 1950 , max_value=2010 ,step = 100 )



st.header('Mas_Vnr_Area')
Mas_Vnr_Area = st.number_input('Note :- ' ,min_value= 0 , max_value=1600 ,step = 100 )





st.header('Exter_Qual')
Exter_Qual =st.selectbox('Note Exter_Qual:- ' , ['TA' , 'Gd' , 'Ex'  , 'Fa'  ])





st.header('Total_Bsmt_SF')
Total_Bsmt_SF = st.number_input('Note :- ' ,min_value= 0 , max_value=6110 ,step = 100 )



st.header('Flr_SF')
Flr_SF = st.number_input('Note :- ' ,min_value= 0 , max_value=6000 ,step = 100 )





st.header('Gr_Liv_Area')
Gr_Liv_Area = st.number_input('Note Gr_Liv_Area:- ' ,min_value= 0 , max_value=6000 ,step = 100 )




st.header('Full_Bath')
Full_Bath = st.selectbox('Note Full_Bath :- ' , [0 , 1 , 2 , 3 , 4])





st.header('Kitchen_Qual')
Kitchen_Qual =st.selectbox('Note Kitchen_Qual:- ' , ['TA' , 'Gd' , 'Ex'  , 'Fa' ,'Po' ])




st.header('TotRms_AbvGrd')
TotRms_AbvGrd = st.selectbox('Note TotRms_AbvGrd :- ' , [0 , 1 , 2 , 3 , 4 ,5,6,7,8,9,10,11,12,13,14,15])




st.header('BsmtFin_SF_1')
BsmtFin_SF_1 = st.number_input('Note BsmtFin_SF_1:- ' ,min_value= 0 , max_value=6000 ,step = 100 )




st.header('Garage_Yr_Blt')
Garage_Yr_Blt = st.number_input('Note Garage_Yr_Blt:- ' ,min_value= 0 , max_value=3000 ,step = 100 )




st.header('Garage_Cars')
Garage_Cars = st.selectbox('Note Garage_Cars :- ' , [0 , 1 , 2 , 3 , 4 ,5 ])




st.header('Garage_Area')
Garage_Area = st.number_input('Note Garage_Area:- ' ,min_value= 0 , max_value=2000 ,step = 100 )



# Making a Input Data


input_data = pd.DataFrame([{
    'Fireplaces' :Fireplaces ,
    'Overall_Qual' :Overall_Qual , 
    'Year_Built' :Year_Built , 
    'Year_Remod_Add' : Year_Remod_Add ,
    'Mas_Vnr_Area' : Mas_Vnr_Area , 
    'Exter_Qual' : Exter_Qual , 
    'Total_Bsmt_SF' : Total_Bsmt_SF , 
    'Flr_SF' : Flr_SF , 
    'Gr_Liv_Area' : Gr_Liv_Area , 
    'Full_Bath' : Full_Bath , 
    'Kitchen_Qual' :Kitchen_Qual , 
    'TotRms_AbvGrd' : TotRms_AbvGrd , 
    'BsmtFin_SF_1' : BsmtFin_SF_1 , 
    'Garage_Yr_Blt' : Garage_Yr_Blt , 
    'Garage_Cars' : Garage_Cars , 
    'Garage_Area' : Garage_Area
}])


if st.button('Predict House'):

    predict = model.predict(input_data)[0]

    final = np.round(predict , 2)

    st.success(f'The Prediction for this House is **{final}**')