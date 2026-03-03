import streamlit as st
import pandas as pd
from datetime import date
from streamlit_gsheets import GSheetsConnection
from PIL import Image

# 1. फोटो और आइकन सेटअप
try:
    img = Image.open("my_photo.jpg")
    st.set_page_config(page_title="पटवारी डायरी", page_icon=img, layout="wide")
except:
    st.set_page_config(page_title="पटवारी डायरी", page_icon="⚖️", layout="wide")

# 2. हेडर: आपकी फोटो और नाम
col1, col2 = st.columns([1, 5])
with col1:
    try:
        st.image(img, width=120)
    except:
        pass
with col2:
    st.title("⚖️ पटवारी डिजिटल डायरी (बड़ोद)")
    st.subheader("✍️ रचयिता: परमानंद त्यागी")

st.divider()

# 3. Google Sheets कनेक्शन
try:
    conn = st.connection("gsheets", type=GSheetsConnection)
    df = conn.read()
except:
    df = pd.DataFrame(columns=["प्रकरण_क्र", "गाँव", "पक्षकार", "पेशी_तारीख", "स्थिति"])

# 4. साइडबार मेनू
menu = st.sidebar.radio("मेनू", ["📋 रिकॉर्ड देखें", "➕ नया प्रकरण जोड़ें"])

if menu == "➕ नया प्रकरण जोड़ें":
    st.markdown("### 📝 नई एंट्री दर्ज करें")
    with st.form("entry_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            p_no = st.text_input("प्रकरण क्रमांक")
            v_name = st.selectbox("गाँव", ["बड़ोद", "मुरैना", "अन्य"])
        with c2:
            p_name = st.text_input("पक्षकार का नाम")
            p_date = st.date_input("पेशी तारीख", value=date.today())
        
        status = st.selectbox("स्थिति", ["लंबित", "पूर्ण"])
        
        if st.form_submit_button("सुरक्षित करें"):
            if p_no and p_name:
                new_row = pd.DataFrame([{
                    "प्रकरण_क्र": p_no, 
                    "गाँव": v_name, 
                    "पक्षकार": p_name, 
                    "पेशी_तारीख": str(p_date), 
                    "स्थिति": status
                }])
                updated_df = pd.concat([df, new_row], ignore_index=True)
                conn.update(data=updated_df)
                st.success(f"परमानंद जी, प्रकरण '{p_no}' सेव हो गया है!")
                st.balloons()
            else:
                st.error("कृपया अनिवार्य जानकारी भरें।")

elif menu == "📋 रिकॉर्ड देखें":
    st.markdown("### 🔍 आपकी डायरी का डेटा")
    st.dataframe(df, use_container_width=True)