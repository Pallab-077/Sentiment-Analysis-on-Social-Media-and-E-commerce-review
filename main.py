from Textblob import TextBlob
import pandas as pd
import streamlit as st

st.header('Sentiment Analysis on reviews')

with st.expander('Analyze Text'):
    text = st.text_input('Text here: ')
    if text:
        blob = TextBlob(text)
        polarity = round(blob.sentiment.polarity, 2)
        subjectivity = round(blob.sentiment.subjectivity, 2)
        st.write('Polarity: ', polarity)
        st.write('Subjectivity: ', subjectivity)

        # Sentiment point with color for output
        if polarity >= 0.5:
            sentiment = 'Positive'
            color = '#4bb543'  # green
        elif polarity <= -0.5:
            sentiment = 'Negative'
            color = '#FF4B4B'  # red
        else:
            sentiment = 'Neutral'
            color = '#F4D03F'  # yellow
        st.markdown(
            f"<span style='color:{color}; font-size:20px; font-weight:bold;'>Sentiment: {sentiment}</span>",
            unsafe_allow_html=True
        )

with st.expander('Analyze CSV'):
    upl = st.file_uploader('Upload file')


    def score(x):
        blob1 = TextBlob(str(x))
        return blob1.sentiment.polarity


    def analyze(x):
        if x >= 0.5:
            return 'Positive'
        elif x <= -0.5:
            return 'Negative'
        else:
            return 'Neutral'


    if upl:
        if upl.name.endswith('.csv'):
            df = pd.read_csv(upl)
        elif upl.name.endswith('.xlsx'):
            df = pd.read_excel(upl)
        else:
            st.error("Please upload a CSV or XLSX file.")

        # Let user choose the column to analyze
        text_columns = df.select_dtypes(include='object').columns.tolist()
        selected_column = st.selectbox('Select column for analysis', text_columns)

        if selected_column:
            df['score'] = df[selected_column].apply(score)
            df['analysis'] = df['score'].apply(analyze)
            st.write(df.head(100))

            # Sentiment summary for whole column
            sentiment_counts = df['analysis'].value_counts()
            st.subheader('Sentiment Summary')
            st.write(f"Positive: {sentiment_counts.get('Positive', 0)}")
            st.write(f"Negative: {sentiment_counts.get('Negative', 0)}")
            st.write(f"Neutral: {sentiment_counts.get('Neutral', 0)}")


            @st.cache_data
            def convert_df(df):
                return df.to_csv(index=False).encode('utf-8')


            csv = convert_df(data)
            st.download_button(
                "Download analyzed data as CSV",
                data=csv,
                file_name='analyzed_data.csv',
                mime='text/csv'
            )
