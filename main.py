import streamlit as st
import json
import re
from api_client import get_public_holidays
from culture_guide import get_cultural_information
from models import Holiday
def save_holidays(holidays):
    with open("holidays.json", "w") as file:
        json.dump(holidays, file, indent=4)


def load_holidays():
    try:
        with open("holidays.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


st.set_page_config(
    page_title="Public Holiday Planner",
    page_icon="🌍"
)

st.title("🌍 Public Holiday & Cultural Awareness Planner")
saved_holidays  = load_holidays()
if saved_holidays:
    st.write("Previously saved holidays:")

    for holiday in saved_holidays:
        st.markdown(f"**{holiday['name']}**")
        st.write(f"Date: {holiday['date']}")
        st.write(f"Country: {holiday['countryCode']}")

        cultural_info = get_cultural_information(holiday["name"])
        st.write("**Cultural Information:**")
        st.write(f"**Meaning:** {cultural_info['meaning']}")
        st.write(f"**Greeting:** {cultural_info['greeting']}")
        st.write(f"**Customs:** {cultural_info['customs']}")
        st.divider()


st.write(
    "Explore public holidays, learn about their cultural meanings "
    "and discover celebrations around the world."
)

st.subheader("Find Public Holidays")

country_code = st.text_input(
    "Enter a country code (e.g. NG for Nigeria)",
    value="NG"
)

year = st.number_input(
    "Select year",
    min_value=2000,
    max_value=2100,
    value=2026
)

def validate_country_code(country_code):
        return bool(re.fullmatch(r"[A-Z]{2}",
     country_code.upper()))

if st.button("Find Holidays"):
    if not validate_country_code(country_code):
        st.error("Please enter a valid two-letter country code, such as NG.")
    else:
        try:
            holidays = get_public_holidays(int(year), country_code.upper())
            save_holidays(holidays)
        except Exception as e:
            st.error(f"Unable to retrieve holidays: {e}")
            holidays = []

    if holidays:
        for holiday in holidays:
            holiday_object = Holiday(
    holiday["name"],
    holiday["date"],
    country_code.upper(),
    holiday["types"]
)
            with st.container(border=True): 
                 st.subheader(holiday_object.name)
        st.write("Date:", holiday_object.date)
        st.write("Type:", ", ".join(holiday_object.holiday_types))

        information = get_cultural_information(holiday_object.name)

        st.write("**Cultural Meaning:**", information["meaning"])
        st.write("**Suggested Greeting:**", information["greeting"])
        st.write("**Customs:**", information["customs"])
    else:
        st.warning("No holidays found. Check your country code and try again.")  


        st.header("Compare Holidays Between Countries")

country1 = st.text_input("Enter first country code", "NG")
country2 = st.text_input("Enter second country code", "US")

if st.button("Compare Holidays"):
    if not validate_country_code(country1) or not validate_country_code(country2):
        st.error("Please enter valid two-letter country codes.")

    elif country1.upper() == country2.upper():
        st.warning("Please enter two different countries.")

    else:
        holidays1 = get_public_holidays(int(year), country1.upper())
        holidays2 = get_public_holidays(int(year), country2.upper())

        st.subheader(f"Holidays in {country1.upper()}")

        if holidays1:
            for holiday in holidays1:
                st.write(holiday["name"], "-", holiday["date"])
        else:
            st.info("No holidays found for the first country.")

        st.subheader(f"Holidays in {country2.upper()}")

        if holidays2:
            for holiday in holidays2:
                st.write(holiday["name"], "-", holiday["date"])
        else:
            st.info("No holidays found for the second country.")