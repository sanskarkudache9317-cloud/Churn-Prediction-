import os
import requests
import gradio as gr

API = os.getenv("API_URL", "http://127.0.0.1:8000")

def predict_churn(tenure, monthly, total, missing_total, contract):
    payload = {
        "tenure": int(tenure),
        "MonthlyCharges": float(monthly),
        "TotalCharges": None if missing_total else float(total),
        "Contract": contract,
    }
    try:
        res = requests.post(API + "/predict", json=payload, timeout=15)
        res.raise_for_status()
        data = res.json()
        return data["prediction"], round(data["churn_probability"], 3)
    except requests.RequestException:
        return "Error", 0.0

demo = gr.Interface(
    fn=predict_churn,
    inputs=[
        gr.Number(label="Tenure (months)", value=2, precision=0),
        gr.Number(label="Monthly charges", value=70.5),
        gr.Number(label="Total charges", value=141.0),
        gr.Checkbox(label="Total charges unavailable", value=False),
        gr.Dropdown(["Month-to-month", "One year", "Two year"], value="Month-to-month", label="Contract"),
    ],
    outputs=[
        gr.Textbox(label="Predicted churn"),
        gr.Number(label="Churn probability"),
    ],
    title="Telco Customer Churn (Gradio)",
)

if __name__ == "__main__":
    demo.launch(server_port=7860)