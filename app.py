import streamlit as st

st.title("My Stream Project")
st.write("This is the place where you can write any describtion or text")

# For Slider
slider_value = st.slider('Select a value:',0,100,50)
st.write(f'You Selected{slider_value}!')

#CheckBox
st.title("Interactive Checkbox Example")

checbox_value = st.checkbox('Check Me!')
if checbox_value:
    st.write("You checked the box!")    
else:
    st.write("You didn't check the box!")

#for Text Input
st.title("Text Input Example")      
text_input_value = st.text_input('Enter some text:')
if text_input_value:
    st.write(f'You entered: {text_input_value}')
    
