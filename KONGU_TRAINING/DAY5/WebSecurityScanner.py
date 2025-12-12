import streamlit as st
import requests

st.set_page_config(page_title="Web Security Scanner", layout="wide")
st.title("WEB SECURITY SCANNER")
st.write("Enter the URL to check for common scanning issues.")
url = st.text_input("Enter URL (Ex: https://example.com)")

sql_payloads = ["'", "\"", "' OR 1=1--", "\" OR 1=1--", "';", "' OR '1'='1"]
xss_payloads = [
    "<script>alert('XSS');</script>",
    "<script>alert(document.cookie);</script>",
    "<img src=x onerror=alert('XSS')>"
]

required = [
    "Content-Security-Policy",
    "X-XSS-Protection",
    "X-Frame-Options",
    "Strict-Transport-Security"
]

def normalize_url(u):
    if not u:
        return ""
    if not u.startswith("http://") and not u.startswith("https://"):
        return "http://" + u
    return u.rstrip("/")

def test_sql_injection(base_url):
    results = []
    base = normalize_url(base_url)
    for payload in sql_payloads:
        try:
            # send payload as a query parameter to avoid creating invalid URLs
            res = requests.get(base, params={"q": payload}, timeout=6, verify=True)
            text = (res.text or "").lower()
            errors = ["mysql", "syntax error", "sql error", "warning", "unclosed quotes", "sqlite", "odbc"]
            if any(err in text for err in errors):
                results.append(f"Potential SQL error detected with payload: {payload}")
        except Exception as e:
            # continue scanning even if one request fails
            results.append(f"Request failed for payload {payload}: {e}")
    return results if results else ["No SQL Injection symptoms detected."]

def test_xss(base_url):
    results = []
    base = normalize_url(base_url)
    for payload in xss_payloads:
        try:
            res = requests.get(base, params={"q": payload}, timeout=6, verify=True)
            body = res.text or ""
            if payload in body:
                results.append(f"Possible reflected XSS (payload found unescaped): {payload}")
        except Exception as e:
            results.append(f"Request failed for payload {payload}: {e}")
    return results if results else ["No XSS symptoms detected."]

def check_headers(base_url):
    missing = []
    base = normalize_url(base_url)
    try:
        res = requests.get(base, timeout=6, verify=True)
        headers = {k: v for k, v in res.headers.items()}
        for h in required:
            if h not in headers:
                missing.append(f"Missing security header: {h}")
    except Exception as e:
        return [f"Unable to fetch headers: {e}"]
    return missing if missing else ["All essential security headers are present."]

def check_https(base_url):
    base = normalize_url(base_url)
    return "HTTPS is enabled." if base.startswith("https://") else "Website is not using HTTPS."

common_paths = [
    "/login", "/config", "/test", "/admin", "/dev", "/backup", "/server-status", "/dashboard"
]

def scan_directories(base_url):
    found = []
    base = normalize_url(base_url)
    for path in common_paths:
        try:
            test_url = base + path
            res = requests.get(test_url, timeout=6, verify=True)
            if res.status_code == 200:
                found.append(f"Accessible sensitive endpoint: {test_url} (200)")
        except Exception:
            # ignore individual failures
            pass
    return found if found else ["No exposed sensitive directories found."]

if st.button("Scan Website"):
    if not url:
        st.error("Please enter a valid URL.")
    else:
        st.markdown("### Running Security Tests")
        with st.spinner("Running SQL injection checks..."):
            sql_results = test_sql_injection(url)
            st.subheader("1. SQL Injection Test")
            for r in sql_results:
                st.write(r)

        with st.spinner("Running XSS checks..."):
            xss_results = test_xss(url)
            st.subheader("2. XSS Test")
            for r in xss_results:
                st.write(r)

        st.subheader("3. Security Headers Check")
        header_results = check_headers(url)
        for r in header_results:
            st.write(r)

        st.subheader("4. HTTPS Check")
        st.write(check_https(url))

        st.subheader("5. Common Sensitive Paths Scan")
        dir_results = scan_directories(url)
        for r in dir_results:
            st.write(r)

        st.success("Scan complete.")