import streamlit as st
import math

st.set_page_config(page_title="THE. CONVERTER.", layout="wide")
st.markdown("<h1 style='font-size:36px;'>THE. CONVERTER.</h1>", unsafe_allow_html=True)

categories = {
    "Core Physical Quantities": {
        "Length/Distance": ["Metres", "Kilometres", "Miles", "Yards", "Inches", "Light-years", "Parsecs"],
        "Mass/Weight": ["Grams", "Kilograms", "Pounds", "Ounces", "Stones"],
        "Time": ["Seconds", "Minutes", "Hours", "Days", "Weeks", "Years", "Centuries"],
        "Area": ["Square Metres", "Square Kilometres", "Square Feet", "Acres", "Hectares"],
        "Volume/Capacity": ["Litres", "Millilitres", "Gallons", "Quarts", "Cups", "Cubic Metres", "Cubic Feet"]
    },
    "Motion & Mechanics": {
        "Speed/Velocity": ["Metres per Second", "Kilometres per Hour", "Miles per Hour", "Knots", "Feet per Second"],
        "Acceleration": ["Metres per Second²", "Feet per Second²", "g-force"],
        "Force": ["Newtons", "Dynes", "Pounds-force"],
        "Pressure": ["Pascals", "Atmospheres", "Bars", "PSI", "Millimetres of Mercury"],
        "Torque": ["Newton-metres", "Pound-feet", "Kilogram-metres"]
    },
    "Energy & Power": {
        "Energy": ["Joules", "Calories", "Kilocalories", "Kilowatt-hours", "BTU", "Electronvolts"],
        "Power": ["Watts", "Horsepower", "Kilowatts", "Megawatts"],
        "Work": ["Joules", "Foot-pounds-force", "Calories"]
    },
    "Thermodynamics": {
        "Temperature": ["Celsius", "Fahrenheit", "Kelvin", "Rankine"],
        "Heat Transfer": ["Joules", "Calories", "BTU"],
        "Specific Heat Capacity": ["Joules per Kilogram-Kelvin", "Calories per Gram-Celsius"]
    },
    "Fluid & Gas": {
        "Flow Rate": ["Cubic Metres per Second", "Litres per Second", "Gallons per Minute", "Cubic Feet per Second"],
        "Density": ["Kilograms per Cubic Metre", "Grams per Cubic Centimetre", "Pounds per Cubic Foot"],
        "Viscosity": ["Pascal-seconds", "Poise"]
    },
    "Light & Optics": {
        "Illumination": ["Lux", "Lumens", "Candela"],
        "Wavelength/Frequency": ["Nanometres", "Micrometres", "Hertz", "Kilohertz", "Terahertz"],
        "Radiation": ["Gray", "Sievert", "Rad", "Rem"]
    },
    "Digital / Computing": {
        "Data Storage": ["Bits", "Bytes", "Kilobytes", "Megabytes", "Gigabytes", "Terabytes", "Petabytes"],
        "Data Transfer": ["Bits per Second", "Kilobits per Second", "Megabits per Second", "Gigabits per Second", "Terabits per Second"]
    },
    "Chemistry / Substance": {
        "Moles/Concentration": ["Moles", "Millimoles", "Molarity (M)", "Normality (N)"],
        "Gas Volume at STP": ["Litres per Mole"]
    },
    "Astronomy / Space": {
        "Distances": ["Light-years", "Parsecs", "Astronomical Units", "Kilometres", "Miles"],
        "Mass": ["Solar Masses", "Earth Masses", "Kilograms"],
        "Time": ["Julian Date", "Sidereal Day", "Earth Years"]
    },
    "Health & Lifestyle": {
        "Calories": ["Kilocalories", "Kilojoules"],
        "BMI": ["Weight (kg)", "Height (m)"],
        "Heart Rate Zones": ["% of Max Heart Rate"]
    },
    "Music & Sound": {
        "Frequency": ["Hertz", "Kilohertz"],
        "Decibels": ["dB SPL", "dBA"],
        "Musical Note ↔ Frequency": ["Note to Frequency"]
    },
    "Random hehe": {
        "Fuel Economy": ["Litres per 100km", "Miles per Gallon (US)", "Miles per Gallon (UK)"],
        "Alcohol Units": ["%ABV", "Proof"],
        "Angles": ["Degrees", "Radians", "Gradians", "Mils"]
    }
}

def convert_length(val, from_unit, to_unit):
    conv = {"Metres":1, "Kilometres":1000, "Miles":1609.34, "Yards":0.9144, "Inches":0.0254, "Light-years":9.461e15, "Parsecs":3.086e16}
    return val * conv[from_unit] / conv[to_unit]

def convert_weight(val, from_unit, to_unit):
    conv = {"Grams":1, "Kilograms":1000, "Pounds":453.592, "Ounces":28.3495, "Stones":6350.29}
    return val * conv[from_unit] / conv[to_unit]

def convert_time(val, from_unit, to_unit):
    conv = {"Seconds":1, "Minutes":60, "Hours":3600, "Days":86400, "Weeks":604800, "Years":31557600, "Centuries":3.15576e9}
    return val * conv[from_unit] / conv[to_unit]

def convert_area(val, from_unit, to_unit):
    conv = {"Square Metres":1, "Square Kilometres":1e6, "Square Feet":0.092903, "Acres":4046.86, "Hectares":10000}
    return val * conv[from_unit] / conv[to_unit]

def convert_volume(val, from_unit, to_unit):
    conv = {"Litres":1, "Millilitres":0.001, "Gallons":3.78541, "Quarts":0.946353, "Cups":0.24, "Cubic Metres":1000, "Cubic Feet":28.3168}
    return val * conv[from_unit] / conv[to_unit]

def convert_speed(val, from_unit, to_unit):
    conv = {"Metres per Second":1, "Kilometres per Hour":0.277778, "Miles per Hour":0.44704, "Knots":0.514444, "Feet per Second":0.3048}
    return val * conv[from_unit] / conv[to_unit]

def convert_acceleration(val, from_unit, to_unit):
    conv = {"Metres per Second²":1, "Feet per Second²":0.3048, "g-force":9.80665}
    return val * conv[from_unit] / conv[to_unit]

def convert_force(val, from_unit, to_unit):
    conv = {"Newtons":1, "Dynes":1e-5, "Pounds-force":4.44822}
    return val * conv[from_unit] / conv[to_unit]

def convert_pressure(val, from_unit, to_unit):
    conv = {"Pascals":1, "Atmospheres":101325, "Bars":1e5, "PSI":6894.76, "Millimetres of Mercury":133.322}
    return val * conv[from_unit] / conv[to_unit]

def convert_torque(val, from_unit, to_unit):
    conv = {"Newton-metres":1, "Pound-feet":1.35582, "Kilogram-metres":9.80665}
    return val * conv[from_unit] / conv[to_unit]

def convert_energy(val, from_unit, to_unit):
    conv = {"Joules":1, "Calories":4.184, "Kilocalories":4184, "Kilowatt-hours":3.6e6, "BTU":1055.06, "Electronvolts":1.60218e-19}
    return val * conv[from_unit] / conv[to_unit]

def convert_power(val, from_unit, to_unit):
    conv = {"Watts":1, "Horsepower":745.7, "Kilowatts":1000, "Megawatts":1e6}
    return val * conv[from_unit] / conv[to_unit]

def convert_work(val, from_unit, to_unit):
    conv = {"Joules":1, "Foot-pounds-force":1.35582, "Calories":4.184}
    return val * conv[from_unit] / conv[to_unit]

def convert_temperature(val, from_unit, to_unit):
    if from_unit == "Celsius": c = val
    elif from_unit == "Fahrenheit": c = (val-32)*5/9
    elif from_unit == "Kelvin": c = val-273.15
    elif from_unit == "Rankine": c = (val-491.67)*5/9
    else: c = val 

    if to_unit == "Celsius": return c
    elif to_unit == "Fahrenheit": return c*9/5+32
    elif to_unit == "Kelvin": return c+273.15
    elif to_unit == "Rankine": return (c+273.15)*9/5

def convert_specific_heat(val, from_unit, to_unit):
    conv = {"Joules per Kilogram-Kelvin":1, "Calories per Gram-Celsius":4.184*1000}
    return val * conv[from_unit] / conv[to_unit]

def convert_heat_transfer(val, from_unit, to_unit):
    conv = {"Joules":1, "Calories":4.184, "BTU":1055.06}
    return val * conv[from_unit] / conv[to_unit]

def convert_flow_rate(val, from_unit, to_unit):
    conv = {"Cubic Metres per Second":1, "Litres per Second":0.001, "Gallons per Minute":0.0000630902, "Cubic Feet per Second":0.0283168}
    return val * conv[from_unit] / conv[to_unit]

def convert_density(val, from_unit, to_unit):
    conv = {"Kilograms per Cubic Metre":1, "Grams per Cubic Centimetre":1000, "Pounds per Cubic Foot":16.0185}
    return val * conv[from_unit] / conv[to_unit]

def convert_viscosity(val, from_unit, to_unit):
    conv = {"Pascal-seconds":1, "Poise":0.1}
    return val * conv[from_unit] / conv[to_unit]

def convert_illumination(val, from_unit, to_unit):
    conv = {"Lux": 1, "Lumens": 1, "Candela": 1} #
    return val * conv[from_unit] / conv[to_unit]

def convert_wavelength_frequency(val, from_unit, to_unit):
    if "metre" in from_unit.lower() or "metre" in to_unit.lower():
        conv = {"Nanometres": 1, "Micrometres": 1000}
        return val * conv[from_unit] / conv[to_unit]
    elif "hertz" in from_unit.lower() or "hertz" in to_unit.lower():
        conv = {"Hertz": 1, "Kilohertz": 1e3, "Terahertz": 1e12}
        return val * conv[from_unit] / conv[to_unit]
    return val

def convert_radiation(val, from_unit, to_unit):
    if from_unit in ["Gray", "Rad"] and to_unit in ["Gray", "Rad"]:
        conv = {"Gray": 1, "Rad": 0.01}
        return val * conv[from_unit] / conv[to_unit]
    elif from_unit in ["Sievert", "Rem"] and to_unit in ["Sievert", "Rem"]:
        conv = {"Sievert": 1, "Rem": 0.01}
        return val * conv[from_unit] / conv[to_unit]
    return val

def convert_data_storage(val, from_unit, to_unit):
    conv = {"Bits":1, "Bytes":8, "Kilobytes":8*1024, "Megabytes":8*1024**2, "Gigabytes":8*1024**3, "Terabytes":8*1024**4, "Petabytes":8*1024**5}
    return val * conv[from_unit] / conv[to_unit]

def convert_data_transfer(val, from_unit, to_unit):
    conv = {"Bits per Second":1, "Kilobits per Second":1e3, "Megabits per Second":1e6, "Gigabits per Second":1e9, "Terabits per Second":1e12}
    return val * conv[from_unit] / conv[to_unit]

def convert_moles_concentration(val, from_unit, to_unit):
    if "Mole" in from_unit or "Mole" in to_unit:
        conv = {"Moles": 1, "Millimoles": 0.001}
        return val * conv[from_unit] / conv[to_unit]
    return val

def convert_distance_astronomy(val, from_unit, to_unit):
    conv = {"Light-years":9.461e15, "Parsecs":3.086e16, "Astronomical Units":1.496e11, "Kilometres":1000, "Miles":1609.34}
    return val * conv[from_unit] / conv[to_unit]

def convert_mass_astronomy(val, from_unit, to_unit):
    conv = {"Solar Masses":1.989e30, "Earth Masses":5.972e24, "Kilograms":1}
    return val * conv[from_unit] / conv[to_unit]

def convert_calories_joules(val, from_unit, to_unit):
    conv = {"Kilocalories": 4184, "Kilojoules": 1000}
    return val * conv[from_unit] / conv[to_unit]

def convert_bmi(weight_kg, height_m):
    if height_m > 0: return weight_kg / (height_m ** 2)
    return None

def heart_rate_zone(max_hr, percent):
    return max_hr * percent / 100

def convert_fuel_economy(val, from_unit, to_unit):
    if from_unit == "Litres per 100km":
        mpg = 235.215 / val
        if to_unit == "Miles per Gallon (US)": return mpg
        elif to_unit == "Miles per Gallon (UK)": return mpg*0.832674
    elif from_unit == "Miles per Gallon (US)":
        l100 = 235.215 / val
        if to_unit == "Litres per 100km": return l100
        elif to_unit == "Miles per Gallon (UK)": return val*0.832674
    elif from_unit == "Miles per Gallon (UK)":
        l100 = 235.215 / val
        if to_unit == "Litres per 100km": return l100
        elif to_unit == "Miles per Gallon (US)": return val/0.832674
    return val

def convert_alcohol(val, from_unit, to_unit):
    if from_unit=="%ABV" and to_unit=="Proof": return val*2
    if from_unit=="Proof" and to_unit=="%ABV": return val/2
    return val

def convert_angles(val, from_unit, to_unit):
    conv = {"Degrees":1, "Radians":180/math.pi, "Gradians":0.9, "Mils":0.05625}
    return val * conv[from_unit] / conv[to_unit]

def convert_frequency(val, from_unit, to_unit):
    conv = {"Hertz": 1, "Kilohertz": 1000}
    return val * conv[from_unit] / conv[to_unit]

note_freq = {"C0":16.35,"C#0":17.32,"D0":18.35,"D#0":19.45,"E0":20.6,"F0":21.83,"F#0":23.12,"G0":24.5,"G#0":25.96,"A0":27.5,"A#0":29.14,"B0":30.87,
             "C1":32.7,"C#1":34.65,"D1":36.71,"D#1":38.89,"E1":41.2,"F1":43.65,"F#1":46.25,"G1":49,"G#1":51.91,"A1":55,"A#1":58.27,"B1":61.74,
             "C2":65.41,"C#2":69.3,"D2":73.42,"D#2":77.78,"E2":82.41,"F2":87.31,"F#2":92.5,"G2":98,"G#2":103.83,"A2":110,"A#2":116.54,"B2":123.47,
             "C3":130.81,"C#3":138.59,"D3":146.83,"D#3":155.56,"E3":164.81,"F3":174.61,"F#3":185,"G3":196,"G#3":207.65,"A3":220,"A#3":233.08,"B3":246.94,
             "C4":261.63,"C#4":277.18,"D4":293.66,"D#4":311.13,"E4":329.63,"F4":349.23,"F#4":369.99,"G4":392,"G#4":415.3,"A4":440,"A#4":466.16,"B4":493.88,
             "C5":523.25,"C#5":554.37,"D5":587.33,"D#5":622.25,"E5":659.26,"F5":698.46,"F#5":739.99,"G5":783.99,"G#5":830.61,"A5":880,"A#5":932.33,"B5":987.77,
             "C6":1046.5,"C#6":1108.73,"D6":1174.66,"D#6":1244.51,"E6":1318.51,"F6":1396.91,"F#6":1479.98,"G6":1567.98,"G#6":1661.22,"A6":1760,"A#6":1864.66,"B6":1975.53,
             "C7":2093,"C#7":2217.46,"D7":2349.32,"D#7":2489.02,"E7":2637.02,"F7":2793.83,"F#7":2959.96,"G7":3135.96,"G#7":3322.44,"A7":3520,"A#7":3729.31,"B7":3951.07,
             "C8":4186.01}

tabs = st.tabs(list(categories.keys()))
for i, cat in enumerate(categories.keys()):
    with tabs[i]:
        st.markdown(f"<h2 style='font-size:28px;'>{cat}</h2>", unsafe_allow_html=True)
        subcats = categories[cat]
        for sub_name, sub_units in subcats.items():
            st.markdown(f"<h3 style='font-size:24px;'>{sub_name}</h3>", unsafe_allow_html=True)
            
            if sub_name == "BMI":
                col_w, col_h, col_b = st.columns([1, 1, 1])
                with col_w:
                    weight = st.number_input("Weight (kg)", min_value=0.0, step=0.01, key=f"{cat}_{sub_name}_weight_input")
                with col_h:
                    height = st.number_input("Height (m)", min_value=0.0, step=0.01, key=f"{cat}_{sub_name}_height_input")
                with col_b:
                    st.write("") 
                    st.write("") 
                    if st.button("Calculate BMI", key=f"{cat}_{sub_name}_btn"):
                        result = convert_bmi(weight, height)
                        if result is not None:
                            st.markdown(f"<h4 style='font-size:22px;'>BMI: {result:.2f} kg/m²</h4>", unsafe_allow_html=True)
                        else:
                            st.error("Height must be greater than zero.")
                continue 
            
            if sub_name == "Heart Rate Zones":
                col_max, col_per, col_res = st.columns([1, 1, 1])
                with col_max:
                    max_hr = st.number_input("Max Heart Rate (e.g., 220-Age)", min_value=0, step=1, key=f"{cat}_{sub_name}_max_hr")
                with col_per:
                    percent = st.number_input("Target % of Max HR", min_value=0, max_value=100, step=1, key=f"{cat}_{sub_name}_percent")
                with col_res:
                    st.write("") 
                    st.write("") 
                    if st.button("Calculate HR Zone", key=f"{cat}_{sub_name}_btn"):
                        result = heart_rate_zone(max_hr, percent)
                        st.markdown(f"<h4 style='font-size:22px;'>Target Heart Rate: {result:.0f} bpm</h4>", unsafe_allow_html=True)
                continue 

            if sub_name == "Musical Note ↔ Frequency":
                col_n, col_f, col_res = st.columns([1, 1, 1])
                with col_n:
                    note = st.selectbox("Select Note", list(note_freq.keys()), key=f"{cat}_{sub_name}_note_select")
                with col_f:
                    st.write("Frequency (Hz) is derived from note.")
                with col_res:
                    st.write("") 
                    st.write("") 
                    if st.button("Get Frequency", key=f"{cat}_{sub_name}_btn"):
                        result = note_freq[note]
                        st.markdown(f"<h4 style='font-size:22px;'>{note} = {result:.2f} Hz</h4>", unsafe_allow_html=True)
                continue

            col1, col2, col3 = st.columns([1,1,1])
            with col1:
                from_unit = st.selectbox("From", sub_units, key=f"{cat}_{sub_name}_from")
            with col2:
                to_unit = st.selectbox("To", sub_units, key=f"{cat}_{sub_name}_to")
            with col3:
                value = st.number_input("Value", min_value=0.0, step=0.01, format="%.5f", key=f"{cat}_{sub_name}_value")
            
            result = None
            if st.button("Convert", key=f"{cat}_{sub_name}_btn"):
                try:
                    if cat=="Core Physical Quantities":
                        if sub_name=="Length/Distance": result=convert_length(value, from_unit, to_unit)
                        elif sub_name=="Mass/Weight": result=convert_weight(value, from_unit, to_unit)
                        elif sub_name=="Time": result=convert_time(value, from_unit, to_unit)
                        elif sub_name=="Area": result=convert_area(value, from_unit, to_unit)
                        elif sub_name=="Volume/Capacity": result=convert_volume(value, from_unit, to_unit)
                    elif cat=="Motion & Mechanics":
                        if sub_name=="Speed/Velocity": result=convert_speed(value, from_unit, to_unit)
                        elif sub_name=="Acceleration": result=convert_acceleration(value, from_unit, to_unit)
                        elif sub_name=="Force": result=convert_force(value, from_unit, to_unit)
                        elif sub_name=="Pressure": result=convert_pressure(value, from_unit, to_unit)
                        elif sub_name=="Torque": result=convert_torque(value, from_unit, to_unit)
                    elif cat=="Energy & Power":
                        if sub_name=="Energy": result=convert_energy(value, from_unit, to_unit)
                        elif sub_name=="Power": result=convert_power(value, from_unit, to_unit)
                        elif sub_name=="Work": result=convert_work(value, from_unit, to_unit)
                    elif cat=="Thermodynamics":
                        if sub_name=="Temperature": result=convert_temperature(value, from_unit, to_unit)
                        elif sub_name=="Heat Transfer": result=convert_heat_transfer(value, from_unit, to_unit) 
                        elif sub_name=="Specific Heat Capacity": result=convert_specific_heat(value, from_unit, to_unit)
                    elif cat=="Fluid & Gas":
                        if sub_name=="Flow Rate": result=convert_flow_rate(value, from_unit, to_unit)
                        elif sub_name=="Density": result=convert_density(value, from_unit, to_unit)
                        elif sub_name=="Viscosity": result=convert_viscosity(value, from_unit, to_unit)
                    elif cat=="Light & Optics": 
                        if sub_name=="Illumination": result=convert_illumination(value, from_unit, to_unit)
                        elif sub_name=="Wavelength/Frequency": result=convert_wavelength_frequency(value, from_unit, to_unit)
                        elif sub_name=="Radiation": result=convert_radiation(value, from_unit, to_unit)
                    elif cat=="Digital / Computing":
                        if sub_name=="Data Storage": result=convert_data_storage(value, from_unit, to_unit)
                        elif sub_name=="Data Transfer": result=convert_data_transfer(value, from_unit, to_unit)
                    elif cat=="Chemistry / Substance": 
                        if sub_name=="Moles/Concentration": result=convert_moles_concentration(value, from_unit, to_unit)
                        elif sub_name=="Gas Volume at STP": result=value
                    elif cat=="Astronomy / Space":
                        if sub_name=="Distances": result=convert_distance_astronomy(value, from_unit, to_unit)
                        elif sub_name=="Mass": result=convert_mass_astronomy(value, from_unit, to_unit)
                        elif sub_name=="Time": result=value 
                    elif cat=="Health & Lifestyle":
                        if sub_name=="Calories": result=convert_calories_joules(value, from_unit, to_unit) 
                    elif cat=="Music & Sound":
                        if sub_name=="Frequency": result=convert_frequency(value, from_unit, to_unit) 
                        elif sub_name=="Decibels": result=value 
                    elif cat=="Misc / Fun / Niche": 
                        if sub_name=="Fuel Economy": result=convert_fuel_economy(value, from_unit, to_unit)
                        elif sub_name=="Alcohol Units": result=convert_alcohol(value, from_unit, to_unit)
                        elif sub_name=="Angles": result=convert_angles(value, from_unit, to_unit)
                    
                    if result is not None:
                        st.markdown(f"<h4 style='font-size:22px;'>Result: {result:.5e} {to_unit}</h4>", unsafe_allow_html=True)
                    else:
                        st.warning("Conversion result is not available.")
                except Exception as e:
                    st.error(f"An error occurred during conversion: {e}")
