import streamlit as st
import datetime
import calendar

# ==========================================
# ENGINEERING CONVERSION DICTIONARIES
# Base Unit = 1.0
# ==========================================

LENGTH_UNITS = {
    "Meter (m)": 1.0, "Centimeter (cm)": 0.01, "Millimeter (mm)": 0.001, "Kilometer (km)": 1000.0,
    "Inch (in)": 0.0254, "Foot (ft)": 0.3048, "Yard (yd)": 0.9144, "Mile (mi)": 1609.344, "Nautical Mile (nmi)": 1852.0,
}
AREA_UNITS = {
    "Square Meter (m²)": 1.0, "Square Kilometer (km²)": 1e6, "Hectare (ha)": 10000.0, "Are (a)": 100.0,
    "Square Foot (ft²)": 0.09290304, "Square Inch (in²)": 0.00064516, "Acre (ac)": 4046.856,
    "Square Yard / Gaj - India (yd²)": 0.836127, "Square Mile (mi²)": 2589988.11, "Bigha - India (approx avg)": 2500.0, "Katha - India": 126.5, 
}
VOLUME_UNITS = {
    "Cubic Meter (m³)": 1.0, "Liter (L)": 0.001, "Milliliter (mL)": 1e-6, "Cubic Centimeter (cc/cm³)": 1e-6,
    "US Liquid Gallon (gal)": 0.00378541, "Imperial Gallon - UK (gal)": 0.00454609, "US Barrel - Oil (bbl)": 0.158987,
    "Cubic Foot (ft³)": 0.0283168, "Cubic Inch (in³)": 1.6387e-5, "Fluid Ounce - US (fl oz)": 2.9574e-5, "Fluid Ounce - UK (fl oz)": 2.8413e-5,
}
MASS_UNITS = {
    "Kilogram (kg)": 1.0, "Gram (g)": 0.001, "Milligram (mg)": 1e-6, "Metric Tonne (t)": 1000.0,
    "Pound (lb)": 0.45359237, "Ounce (oz)": 0.02834952, "US Short Ton (ton)": 907.18474,
    "UK Long Ton (ton)": 1016.04691, "Stone - UK (st)": 6.35029318, "Quintal": 100.0, "Tola - India": 0.0116638,
}
FORCE_UNITS = {"Newton (N)": 1.0, "Kilonewton (kN)": 1000.0, "Pound-force (lbf)": 4.44822, "Kilogram-force (kgf)": 9.80665, "Dyne (dyn)": 1e-5, "Ounce-force (ozf)": 0.2780139}
TORQUE_UNITS = {"Newton-meter (N·m)": 1.0, "Pound-foot (lbf·ft)": 1.355818, "Pound-inch (lbf·in)": 0.1129848, "Kilogram-meter (kgf·m)": 9.80665}
VELOCITY_UNITS = {"Meter per second (m/s)": 1.0, "Kilometer per hour (km/h)": 1/3.6, "Mile per hour (mph)": 0.44704, "Foot per second (ft/s)": 0.3048, "Knot (kn)": 0.514444}
ENERGY_UNITS = {
    "Joule (J)": 1.0, "Kilojoule (kJ)": 1000.0, "Megajoule (MJ)": 1e6, "Calorie (cal)": 4.184, "Kilocalorie (kcal)": 4184.0,
    "British Thermal Unit (BTU)": 1055.06, "Kilowatt-hour (kWh)": 3.6e6, "Electronvolt (eV)": 1.60218e-19,
}
POWER_UNITS = {
    "Watt (W)": 1.0, "Kilowatt (kW)": 1000.0, "Megawatt (MW)": 1e6, "Horsepower - Mechanical (hp)": 745.699872,
    "Horsepower - Metric (PS)": 735.49875, "BTU per hour (BTU/hr)": 0.293071, "Ton of Refrigeration (TR)": 3516.85,
}
CURRENT_UNITS = {"Ampere (A)": 1.0, "Milliampere (mA)": 1e-3, "Microampere (µA)": 1e-6, "Kiloampere (kA)": 1000.0}
VOLTAGE_UNITS = {"Volt (V)": 1.0, "Millivolt (mV)": 1e-3, "Microvolt (µV)": 1e-6, "Kilovolt (kV)": 1000.0, "Megavolt (MV)": 1e6}
RESISTANCE_UNITS = {"Ohm (Ω)": 1.0, "Milliohm (mΩ)": 1e-3, "Kiloohm (kΩ)": 1000.0, "Megaohm (MΩ)": 1e6}
CAPACITANCE_UNITS = {"Farad (F)": 1.0, "Millifarad (mF)": 1e-3, "Microfarad (µF)": 1e-6, "Nanofarad (nF)": 1e-9, "Picofarad (pF)": 1e-12}
INDUCTANCE_UNITS = {"Henry (H)": 1.0, "Millihenry (mH)": 1e-3, "Microhenry (µH)": 1e-6}
FREQUENCY_UNITS = {"Hertz (Hz)": 1.0, "Kilohertz (kHz)": 1000.0, "Megahertz (MHz)": 1e6, "Gigahertz (GHz)": 1e9, "RPM (rev/min)": 1.0/60.0}
DATA_STORAGE_UNITS = {
    "Byte (B)": 1.0, "Bit (b)": 0.125, "Kilobyte (KB)": 1024.0, "Megabyte (MB)": 1048576.0, 
    "Gigabyte (GB)": 1073741824.0, "Terabyte (TB)": 1099511627776.0, "Petabyte (PB)": 1.1259e15
}
DATA_TRANSFER_UNITS = {
    "Bit per second (bps)": 1.0, "Kilobit per sec (kbps)": 1000.0, "Megabit per sec (Mbps)": 1e6, "Gigabit per sec (Gbps)": 1e9,
    "Byte per second (B/s)": 8.0, "Kilobyte per sec (KB/s)": 8000.0, "Megabyte per sec (MB/s)": 8e6, "Gigabyte per sec (GB/s)": 8e9
}
PRESSURE_UNITS = {
    "Pascal (Pa)": 1.0, "Kilopascal (kPa)": 1000.0, "Megapascal (MPa)": 1e6, "Gigapascal (GPa)": 1e9, "Bar (bar)": 1e5,
    "Millibar (mbar)": 100.0, "Barye (Ba)": 0.1, "Standard Atmosphere (atm)": 101325.0, "Technical Atmosphere (at)": 98066.5,
    "Pounds per square inch (psi)": 6894.75729, "Pounds per square foot (psf)": 47.880258, "Ounces per square inch (ozf/in²)": 430.922,
    "Tons per square inch (tsi) - UK": 15444256.3072, "Tons per square inch (tsi) - US": 13789514.586,
    "Torr (Torr)": 101325.0 / 760.0, "Millimeters of Mercury (mmHg)": 133.322387, "Centimeters of Mercury (cmHg)": 1333.2238,
    "Inches of Mercury (inHg)": 3386.389, "Millimeters of Water (mmH₂O)": 9.80665, "Centimeters of Water (cmH₂O)": 98.0665,
    "Inches of Water (inH₂O)": 249.0889, "Kilogram-force per sq cm (kgf/cm²)": 98066.5,
}
DENSITY_UNITS = {"Kilogram/cubic meter (kg/m³)": 1.0, "Gram/cubic centimeter (g/cm³)": 1000.0, "Pound/cubic foot (lb/ft³)": 16.01846, "Pound/US gallon (ppg)": 119.8264, "Ounce/cubic inch (oz/in³)": 1729.99}
VOLUMETRIC_FLOW_UNITS = {"Cubic meter per second (m³/s)": 1.0, "Cubic meter per hour (m³/h)": 1/3600, "Liter per second (L/s)": 0.001, "Liter per minute (L/min)": 1/60000, "US Gallon per minute (GPM)": 6.309e-5, "Cubic foot per second (cfs)": 0.0283168, "Cubic foot per minute (cfm)": 0.000471947, "Barrel per day - Oil (bbl/d)": 1.84013e-6}
DYNAMIC_VISCOSITY_UNITS = {"Pascal-second (Pa·s)": 1.0, "Poise (P)": 0.1, "Centipoise (cP)": 0.001, "Pound-force second/sq ft (lbf·s/ft²)": 47.88026}
KINEMATIC_VISCOSITY_UNITS = {"Square meter per second (m²/s)": 1.0, "Stoke (St)": 1e-4, "Centistoke (cSt)": 1e-6, "Square foot per second (ft²/s)": 0.092903}

LINEAR_CATEGORIES = {
    "Area": AREA_UNITS,
    "Capacitance": CAPACITANCE_UNITS,
    "Current": CURRENT_UNITS,
    "Data Storage": DATA_STORAGE_UNITS,
    "Data Transfer Rate": DATA_TRANSFER_UNITS,
    "Density": DENSITY_UNITS,
    "Dynamic Viscosity": DYNAMIC_VISCOSITY_UNITS,
    "Energy": ENERGY_UNITS,
    "Force": FORCE_UNITS,
    "Frequency": FREQUENCY_UNITS,
    "Inductance": INDUCTANCE_UNITS,
    "Kinematic Viscosity": KINEMATIC_VISCOSITY_UNITS,
    "Length": LENGTH_UNITS,
    "Mass & Weight": MASS_UNITS,
    "Power": POWER_UNITS,
    "Pressure": PRESSURE_UNITS,
    "Resistance": RESISTANCE_UNITS,
    "Torque": TORQUE_UNITS,
    "Velocity & Speed": VELOCITY_UNITS,
    "Volume": VOLUME_UNITS,
    "Volumetric Flow Rate": VOLUMETRIC_FLOW_UNITS,
}

TEMPERATURE_UNITS = [
    "Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)", "Rankine (°R)", "Reaumur (°Re)"
]

def convert_temp(value, from_u, to_u):
    if from_u == "Celsius (°C)": c = value
    elif from_u == "Fahrenheit (°F)": c = (value - 32) * 5/9
    elif from_u == "Kelvin (K)": c = value - 273.15
    elif from_u == "Rankine (°R)": c = (value - 491.67) * 5/9
    elif from_u == "Reaumur (°Re)": c = value * 5/4
        
    if to_u == "Celsius (°C)": return c
    elif to_u == "Fahrenheit (°F)": return c * 9/5 + 32
    elif to_u == "Kelvin (K)": return c + 273.15
    elif to_u == "Rankine (°R)": return (c + 273.15) * 9/5
    elif to_u == "Reaumur (°Re)": return c * 4/5

# ==========================================
# STREAMLIT APP LOGIC
# ==========================================

st.set_page_config(page_title="Ultimate Unit Converter", page_icon="📐", layout="wide")

st.markdown("""
<style>
    /* Change ALL text to Times New Roman */
    * {
        font-family: 'Times New Roman', Times, serif !important;
    }
    /* Specifically protect Streamlit icons from being overridden by Times New Roman */
    svg, svg *, [data-baseweb="icon"], [data-baseweb="icon"] *, [class*="icon"], [class*="Icon"] {
        font-family: 'Material Icons', 'Material Symbols Rounded', sans-serif !important;
    }
    .main-title {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1E3A8A;
        margin-bottom: 2rem;
        text-align: center;
    }
    .result-box {
        background: linear-gradient(135deg, #EFF6FF 0%, #DBEAFE 100%);
        padding: 30px 20px;
        border-radius: 16px;
        text-align: center;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        margin: 30px 0;
        border: 1px solid #BFDBFE;
    }
    .result-value {
        font-size: 2.5rem;
        font-weight: 800;
        color: #1D4ED8;
        margin: 10px 0;
        word-break: break-all;
    }
    .result-label {
        font-size: 1rem;
        color: #4B5563;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .equation-text {
        font-size: 1.2rem;
        color: #6B7280;
        margin-top: 15px;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-title">Ultimate Unit Converter</h1>', unsafe_allow_html=True)

# Category Selection (Main Page)
category_list = sorted(list(LINEAR_CATEGORIES.keys()) + ["Temperature", "Age & Date Calculator"])
category = st.selectbox("What do you want to calculate?", category_list)

st.markdown(f'<h3 style="text-align: center; color: #4B5563;">{category}</h3>', unsafe_allow_html=True)
st.markdown("---")


if category == "Age & Date Calculator":
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date / Date of Birth:", value=datetime.date(2003, 4, 5), min_value=datetime.date(1, 1, 1), max_value=datetime.date(9999, 12, 31))
    with col2:
        end_date = st.date_input("End Date:", value=datetime.date(2004, 5, 4), min_value=datetime.date(1, 1, 1), max_value=datetime.date(9999, 12, 31))

    # Calculate day of week
    start_day_name = start_date.strftime("%A")
    end_day_name = end_date.strftime("%A")

    # Calculate exact duration (Years, Months, Days)
    is_negative = False
    s_date, e_date = start_date, end_date
    if s_date > e_date:
        is_negative = True
        s_date, e_date = e_date, s_date

    years = e_date.year - s_date.year
    months = e_date.month - s_date.month
    days = e_date.day - s_date.day

    if days < 0:
        months -= 1
        if e_date.month == 1:
            pm_year, pm_month = e_date.year - 1, 12
        else:
            pm_year, pm_month = e_date.year, e_date.month - 1
        days_in_pm = calendar.monthrange(pm_year, pm_month)[1]
        days += days_in_pm

    if months < 0:
        years -= 1
        months += 12
        
    duration_str = f"{years} years, {months} months, and {days} days"
    if is_negative:
        duration_str = f"Negative ({duration_str})"

    st.markdown(f"""
    <div class="result-box">
        <div class="result-label">Total Duration</div>
        <div class="result-value" style="font-size: 2.2rem; color: #1D4ED8;">{duration_str}</div>
        <div class="equation-text">From <b>{start_date.strftime('%B %d, %Y')}</b> to <b>{end_date.strftime('%B %d, %Y')}</b></div>
        <div style="margin-top: 20px; padding-top: 15px; border-top: 1px dashed #BFDBFE; text-align: left; color: #4B5563;">
            <div style="font-weight: 600; font-size: 0.95rem; margin-bottom: 8px;">Day of the Week:</div>
            <div style="font-family: monospace; font-size: 0.95rem; background: rgba(255,255,255,0.5); padding: 10px; border-radius: 8px;">
                Start Date fell on a: <span style="color: #10B981; font-weight: bold;">{start_day_name}</span><br/>
                End Date fell on a: <span style="color: #10B981; font-weight: bold;">{end_day_name}</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

else:
    # Input Section for standard conversions
    col1, col2 = st.columns(2)

    if category == "Temperature":
        units_list = TEMPERATURE_UNITS
    else:
        units_list = list(LINEAR_CATEGORIES[category].keys())

    with col1:
        from_unit = st.selectbox("From:", options=units_list, index=0)
        value = st.number_input("Enter Value:", value=1.0, format="%f")

    with col2:
        to_idx = 1 if len(units_list) > 1 else 0
        to_unit = st.selectbox("To:", options=units_list, index=to_idx)

    # Calculation
    if category == "Temperature":
        result = convert_temp(value, from_unit, to_unit)
    else:
        base_dict = LINEAR_CATEGORIES[category]
        value_in_base = value * base_dict[from_unit]
        result = value_in_base / base_dict[to_unit]

    # Formatting helpers
    def get_symbol(unit_string):
        if "(" in unit_string and ")" in unit_string:
            return unit_string.split("(")[-1].split(")")[0]
        return ""

    def fmt_num(n):
        if n == 0: return "0"
        if abs(n) < 1e-4 or abs(n) >= 1e6:
            return f"{n:.6e}"
        else:
            fmt = f"{n:.6f}".rstrip('0').rstrip('.')
            return fmt if fmt else "0"

    sym_from = get_symbol(from_unit)
    sym_to = get_symbol(to_unit)
    formatted_result = fmt_num(result)
    formatted_value = fmt_num(value)

    # Generation of Conversion Steps logic
    if category == "Temperature":
        if from_unit == to_unit:
            formula_text = "N/A"
            step_text = f"{formatted_value} {sym_from} = {formatted_result} {sym_to}"
        else:
            formula_text = f"Algebraic temperature conversion applied."
            step_text = f"Formula evaluated from {from_unit} to {to_unit} = {formatted_result} {sym_to}"
    else:
        conversion_factor = base_dict[from_unit] / base_dict[to_unit]
        fmt_factor = fmt_num(conversion_factor)
        formula_text = f"1 {sym_from} = {fmt_factor} {sym_to}"
        step_text = f"{formatted_value} {sym_from} &times; {fmt_factor} = {formatted_result} {sym_to}"

    # Render Result Box
    st.markdown(f"""
    <div class="result-box">
        <div class="result-label">Converted Result</div>
        <div class="result-value">{formatted_result} <span style="font-size: 1.5rem; color: #3B82F6;">{sym_to}</span></div>
        <div class="equation-text">{formatted_value} {sym_from} &nbsp;=&nbsp; {formatted_result} {sym_to}</div>
        <div style="margin-top: 20px; padding-top: 15px; border-top: 1px dashed #BFDBFE; text-align: left; color: #4B5563;">
            <div style="font-weight: 600; font-size: 0.95rem; margin-bottom: 8px;">Conversion Steps:</div>
            <div style="font-family: monospace; font-size: 0.95rem; background: rgba(255,255,255,0.5); padding: 10px; border-radius: 8px;">
                1. Multiply by conversion factor: <span style="color: #1D4ED8;">{formula_text}</span><br/>
                2. Calculation: <span style="color: #1D4ED8;">{step_text}</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
