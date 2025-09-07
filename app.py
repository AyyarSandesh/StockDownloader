import yfinance as yf
import pandas as pd
import streamlit as st
from io import BytesIO

st.title("📈 Stock Data Downloader")

# --- Input for ticker ---
ticker = st.text_input("Enter Stock Ticker (e.g., AAPL, RELIANCE.NS)", "AAPL")

if ticker:
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="max")

        if not hist.empty:
            # --- Show available date range ---
            min_date = hist.index.min().date()
            max_date = hist.index.max().date()
            st.write(f"Available data from **{min_date}** to **{max_date}**")

            # --- Date selection ---
            start_date = st.date_input("Start Date", min_date, min_value=min_date, max_value=max_date)
            end_date = st.date_input("End Date", max_date, min_value=min_date, max_value=max_date)

            if start_date <= end_date:
                # --- Download filtered data ---
                data = yf.download(ticker, start=start_date, end=end_date)

                st.dataframe(data.tail(10))  # show last 10 rows

                # --- Download to Excel ---
                output = BytesIO()
                data.to_excel(output, index=True)
                st.download_button(
                    label="📥 Download Excel",
                    data=output.getvalue(),
                    file_name=f"{ticker}_historical_data.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
            else:
                st.error("⚠️ End date must be after start date")
        else:
            st.error("⚠️ No data available for this ticker.")
    except Exception as e:
        st.error(f"Error: {e}")
