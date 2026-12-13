
import streamlit as st
import requests
import ipaddress

st.set_page_config(
    page_title="MR.X SENTINEL",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #080d18;
    color: #e5e7eb;
}
.block-container {
    padding-top: 2rem;
}
h1, h2, h3 {
    color: #38bdf8;
}
div[data-testid="stMetric"] {
    background: #111827;
    border: 1px solid #1e293b;
    padding: 18px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ MR.X SENTINEL")
st.caption("IP Threat Intelligence & SOC Investigation Platform")

st.divider()

st.subheader("IP Intelligence Investigation")

ip_address = st.text_input(
    "Target IP Address",
    placeholder="Example: 8.8.8.8"
)

if st.button("Start Investigation", type="primary"):

    try:
        target_ip = ipaddress.ip_address(ip_address.strip())

        if not target_ip.is_global:
            st.warning("Enter a public global IP address.")
        else:
            with st.spinner("Collecting intelligence..."):

                response = requests.get(
                    f"http://ip-api.com/json/{target_ip}",
                    params={
                        "fields": "status,message,country,regionName,city,isp,org,as,query,timezone"
                    },
                    timeout=15
                )

            if response.status_code == 200:
                data = response.json()

                if data.get("status") == "success":

                    st.success("IP investigation completed")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.metric("Country", data.get("country", "Unknown"))

                    with col2:
                        st.metric("City", data.get("city", "Unknown"))

                    with col3:
                        st.metric("Timezone", data.get("timezone", "Unknown"))

                    st.subheader("Network Intelligence")

                    st.write("**IP Address:**", data.get("query"))
                    st.write("**ISP:**", data.get("isp"))
                    st.write("**Organization:**", data.get("org"))
                    st.write("**ASN:**", data.get("as"))
                    st.write("**Region:**", data.get("regionName"))

                    st.info(
                        "Geolocation is approximate and does not identify "
                        "the exact physical location of a device."
                    )

                else:
                    st.error(data.get("message", "IP lookup failed."))

            else:
                st.error(f"API error: HTTP {response.status_code}")

    except ValueError:
        st.error("Invalid IP address. Please enter a valid IPv4 or IPv6 address.")

    except requests.exceptions.Timeout:
        st.error("Connection timed out. Try again.")

    except requests.exceptions.RequestException as error:
        st.error(f"Network error: {error}")

st.divider()

st.caption("MR.X SENTINEL | Defensive Security Intelligence")
