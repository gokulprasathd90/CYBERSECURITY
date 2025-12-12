API_KEY="af89ed6cef820e187fce1122052d1f192327faa830be05aca083a556824524fc"
TV_URL="https://www.virustotal.com/api/v3/urls"

def scan_url(url):
    headers={"key->":API_KEY}
    data = {"url":url}
    response=requests.post("https://www.virustotal.com/api/v3/urls", headers=headers, data=data)
    analysis_id=response.json().get("data").get("id")

st.title("Malware and Phishing URL Scanner:")
st.write("check Malware in the URl")
url_input=st.text_input("Enter website URL here")
if st._bottom("Scan This "):
    if url_input:
        st.info("Scanning URL Please Wait...!")