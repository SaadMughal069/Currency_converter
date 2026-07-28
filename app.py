import streamlit as st
from currency import convert_currency

st.title("💱 Currency Converter")

amount = st.number_input("Enter Amount",min_value=1.0)

currencies = [
    "USD",
    "PKR",
    "EUR",
    "GBP",
    "AED",
    "SAR",
    "CNY",
    "JPY",
    "INR"
]

from_currency = st.selectbox("From",currencies)

to_currency = st.selectbox("To",currencies)

if st.button("Convert"):

    result = convert_currency(amount,from_currency,to_currency)

    if result:
        st.success(  f"{amount} {from_currency} = {result:.2f} {to_currency}" )
    else:
        st.error("Conversion failed")