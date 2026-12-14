class Holiday:
    def __init__(self, name, date, country_code, holiday_types):
        self.name = name
        self.date = date
        self.country_code = country_code
        self.holiday_types = holiday_types

    def display_details(self):
        return (
            f"Holiday: {self.name}\n"
            f"Date: {self.date}\n"
            f"Country: {self.country_code}\n"
            f"Type: {', '.join(self.holiday_types)}"
        )