import streamlit as st  # <--- CHANGED: Import streamlit instead of tkinter

# 1. Title (Replaces window.title)
st.title("My Sum App")

# 2. Input Boxes (Replaces tk.Entry)
# We use 'number_input' so the user can only type numbers
num1 = st.number_input("Enter First Number", value=0)
num2 = st.number_input("Enter Second Number", value=0)

# 3. Button and Logic (Replaces the calculate_sum function & button.pack)
if st.button("Calculate Sum"):
    # This block only runs when the button is clicked
    result = num1 + num2
    
    # 4. Show Result (Replaces messagebox.showinfo)
    st.success(f"The sum is: {result}")