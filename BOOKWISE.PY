import streamlit as st

st.set_page_config(page_title="ARJ Vertex - Skin Care", page_icon="✨", layout="centered")

# Pink Animated Background
st.markdown("""
<style>
.stApp {
    background: linear-gradient(-45deg, #ff9a9e, #fecfef, #f6d365, #ff6b81);
    background-size: 400% 400%;
    animation: gradient 15s ease infinite;
    color: white;
}
@keyframes gradient {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}
</style>
""", unsafe_allow_html=True)

try:
    st.image("logo.jpg", width=200)
except:
    pass

st.title("✨ ARJ Vertex Skin Care Clinic")
st.write("Book your appointment in 30 seconds")
st.divider()

name = st.text_input("Your Name")
phone = st.text_input("Your Phone Number")
doctor = st.selectbox("Select Doctor", ["Doctor Fatima", "Doctor Ahmed"])
service = st.selectbox("Select Service", ["Facial", "Acne Treatment", "Laser", "Botox", "Skin Whitening", "Chemical Peel"])
date = st.date_input("Select Date")
time = st.selectbox("Select Time", ["10:00 AM", "11:00 AM", "12:00 PM", "2:00 PM", "4:00 PM", "6:00 PM"])

st.divider()

if st.button("✅ Confirm Booking on WhatsApp", use_container_width=True):
    if name and phone:
        message = f"Assalamualaikum, I want to book an appointment.%0AName: {name}%0APhone: {phone}%0ADoctor: {doctor}%0AService: {service}%0ADate: {date}%0ATime: {time}"
        whatsapp_link = f"https://wa.me/923000000000?text={message}"
        st.success(f"Thank you {name}! Your booking is ready.")
        st.markdown(f"[👉 Click here to send on WhatsApp]({whatsapp_link})")
    else:
        st.error("Please enter your Name and Phone Number")

st.caption("Powered by ARJ Vertex")
