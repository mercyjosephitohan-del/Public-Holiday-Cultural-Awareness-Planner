def get_cultural_information(holiday_name):

    cultural_information = {

        "Christmas Day": {
            "meaning": "Christmas celebrates the birth of Jesus Christ.",
            "greeting": "Merry Christmas!",
            "customs": "People attend church services, exchange gifts and share meals."
        },

        "New Year's Day": {
            "meaning": "New Year's Day marks the beginning of a new calendar year.",
            "greeting": "Happy New Year!",
            "customs": "People celebrate with family, friends and special events."
        },

        "Good Friday": {
            "meaning": "Good Friday commemorates the crucifixion of Jesus Christ.",
            "greeting": "Have a blessed Good Friday.",
            "customs": "Many Christians attend church services and observe a period of reflection."
        },

        "Easter Sunday": {
            "meaning": "Easter celebrates the resurrection of Jesus Christ.",
            "greeting": "Happy Easter!",
            "customs": "People attend church services, sing songs and celebrate with family."
        },

        "Independence Day": {
            "meaning": "Independence Day celebrates a country's freedom from colonial rule.",
            "greeting": "Happy Independence Day!",
            "customs": "Celebrations may include parades, flag displays and cultural events."
        },

        "Labour Day": {
            "meaning": "Labour Day recognises workers and their contributions to society.",
            "greeting": "Happy Workers' Day!",
            "customs": "Workers and organisations may hold events and celebrations."
        },

        "Eid al-Fitr": {
            "meaning": "Eid al-Fitr marks the end of the Islamic holy month of Ramadan.",
            "greeting": "Eid Mubarak!",
            "customs": "Muslims attend prayers, share meals, give charity and visit loved ones."
        },

        "Eid al-Adha": {
            "meaning": "Eid al-Adha commemorates Prophet Ibrahim's devotion and willingness to obey God.",
            "greeting": "Eid Mubarak!",
            "customs": "Muslims pray, share meals, give to those in need and spend time with family."
        }
    }

    return cultural_information.get(
        holiday_name,
        {
            "meaning": "Cultural information is not yet available.",
            "greeting": "Happy celebration!",
            "customs": "Customs vary across countries and communities."
        }
    )