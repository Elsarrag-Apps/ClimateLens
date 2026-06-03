# ClimateLens

Weather File Intelligence Platform for comparing CIBSE TRY, DSY and future climate weather files.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Hybrid behaviour

ClimateLens checks the internal Hoare Lea weather library path:

`P:\Managed Data\External Design Data\CIBSE Climate Data\2025 Climate Data\CIBSE2025Weatherv1.1_FULLSET\Combined_TRYDSY_All`

If the path is available, the Weather Library page indexes files automatically. If not, users can still use Upload Mode.
