import streamlit as st
import pandas as pd

st.set_page_config(page_title="FairLens v1", layout="wide")
st.title("FairLens — Performance Review Auditor (v1)")
st.caption("Paste a performance review to detect vague or potentially biased wording.")

# Simple rule lists for MVP (free, no API needed)
VAGUE = ["hard worker", "good attitude", "average", "improve communication", "team player", "works well under pressure"]
BIAS = ["young", "old", "energetic", "emotional", "bossy", "cultural fit", "girls", "guys"]

default_text = "He has a good attitude but needs to step up. Not a good fit for the energetic culture."
text = st.text_area("Review text", value=default_text, height=220)

if st.button("Analyze", type="primary"):
    found = []
    lowered = text.lower()
    for term in VAGUE + BIAS:
        start = 0
        while True:
            idx = lowered.find(term, start)
            if idx == -1:
                break
            found.append({
                "Phrase": term,
                "Category": "Vague" if term in VAGUE else "Bias",
                "Index": idx
            })
            start = idx + len(term)

    st.subheader("Findings")
    if not found:
        st.success("No obvious vague or biased phrasing found with the v1 rules. ✅")
    else:
        df = pd.DataFrame(found)
        st.dataframe(df, use_container_width=True)
        st.info("Tip: Replace vague words with behavior-based examples (who/what/how often/result).")

st.divider()
st.write("**User flow:** Home → Paste Appraisal → Analyze → View Flags → Export (coming soon)")
