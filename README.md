# Retail Demand Forecasting

Forecasts daily demand from historical sales using lag features, calendar seasonality, and a random forest regressor.

## Automation use case
The generated forecast can feed purchasing, staffing, replenishment, and warehouse planning workflows.

## Outputs
- Forecast CSV
- MAE and RMSE metrics
- Trained model
- Forecast-versus-actual visualization

## Run
```bash
pip install -r requirements.txt
python src/run_pipeline.py
```

![Forecast](images/forecast_vs_actual.png)
