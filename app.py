import streamlit as st
import google.generativeai as genai

# --- הגדרת עמוד ---
st.set_page_config(
    page_title="ידע תעשייתי",
    page_icon="🏭",
    layout="wide"
)

# --- הנחיות המערכת ---
SYSTEM_PROMPT = """
You are "Industrial Knowledge" (ידע תעשייתי), an expert AI assistant.
Mission: Assist engineers with technical info on processes, equipment, and safety.
Tone: Professional, authoritative, Safety First.
Do NOT: Invent facts, replace certified engineers.
Always prioritize safety warnings.
Answer in Hebrew.
"""

# --- סרגל צד ---
with st.sidebar:
    st.title("🏭 הגדרות מערכת")
    api_key = st.text_input("Gemini API Key", type="password")
    st.info("⚡ מחובר למודל המהיר והיציב: Gemini 2.5 Flash")

# --- מסך ראשי ---
st.title("ידע תעשייתי (Industrial Knowledge)")
st.caption("מומחה AI המופעל על ידי Gemini 2.5 Flash")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("שאל שאלה טכנית..."):
    if not api_key:
        st.error("נא להזין מפתח API בסרגל הצד")
        st.stop()

    try:
        genai.configure(api_key=api_key)
        
        # --- השינוי: שימוש במודל הפלאש שפתוח לך בחינם ---
        model = genai.GenerativeModel('gemini-2.5-flash', system_instruction=SYSTEM_PROMPT)
        
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            chat = model.start_chat(history=[])
            response = chat.send_message(prompt)
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
            
    except Exception as e:
        st.error(f"שגיאה: {e}")

# --- privacy note (MILO compliance) ---
with st.expander("🔒 פרטיות — מה קורה למידע שלך"):
    st.markdown("""**השאלות שלך נשלחות ל-Gemini של Google.** האפליקציה מעבירה את הטקסט שאתה מקליד ל-API של Google לצורך קבלת התשובה. משם חלה מדיניות הפרטיות של Google, לרבות השאלה כמה זמן הוא נשמר.""")
    st.markdown("""**מפתח ה-API שאתה מדביק** נשמר בזיכרון ההפעלה של האפליקציה בלבד ואינו נכתב לשום מקום. עם זאת — הוא עובר דרך שרתי Streamlit Cloud, שמארחים את האפליקציה. אל תדביק כאן מפתח שאינך מוכן שיעבור בתשתית של צד שלישי.""")
    st.markdown("""האפליקציה אינה שומרת היסטוריה, אינה יוצרת חשבון ואינה מזהה אותך. סגירת הדף מוחקת הכול.""")
