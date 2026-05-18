import streamlit as st
from review_workflow import workflow  # import your compiled graph

st.title("📋 Write a quick review of your product.")

# Input box for user review
user_review = st.text_area("Your review/feedback matters! ", "")

if st.button("Submit :)"):
    if user_review.strip():
        # Prepare initial state
        initial_state = {"review": user_review}

        # Run workflow
        final_state = workflow.invoke(initial_state)

        # Display results
        st.subheader("🔎 Sentiment")
        st.write(final_state.get("sentiment", "N/A"))

        if "diagnosis" in final_state:
            st.subheader("🩺 Diagnosis")
            st.json(final_state["diagnosis"])

        st.subheader("💬 Response")
        st.write(final_state.get("response", "N/A"))
    else:
        st.warning("Please enter a review before analyzing.")
