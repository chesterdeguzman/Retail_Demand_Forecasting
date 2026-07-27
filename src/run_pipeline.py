from pathlib import Path
import pandas as pd, numpy as np, joblib, matplotlib.pyplot as plt, json
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/'data/daily_sales.csv',parse_dates=['date'])
agg=df.groupby('date',as_index=False).units_sold.sum().sort_values('date')
for lag in [1,7,14,28]: agg[f'lag_{lag}']=agg.units_sold.shift(lag)
agg['dow']=agg.date.dt.dayofweek; agg['month']=agg.date.dt.month; agg['dayofyear']=agg.date.dt.dayofyear
agg=agg.dropna()
features=['lag_1','lag_7','lag_14','lag_28','dow','month','dayofyear']
cut=int(len(agg)*.8); tr,te=agg.iloc[:cut],agg.iloc[cut:]
model=RandomForestRegressor(n_estimators=180,min_samples_leaf=3,random_state=42,n_jobs=-1)
model.fit(tr[features],tr.units_sold); pred=model.predict(te[features])
metrics={'mae':float(mean_absolute_error(te.units_sold,pred)),'rmse':float(mean_squared_error(te.units_sold,pred)**.5)}
(ROOT/'outputs/metrics.json').write_text(json.dumps(metrics,indent=2))
out=te[['date','units_sold']].copy(); out['forecast_units']=np.round(pred,0); out.to_csv(ROOT/'outputs/demand_forecast.csv',index=False)
joblib.dump(model,ROOT/'models/demand_forecast_model.joblib')
plt.plot(out.date.tail(120),out.units_sold.tail(120),label='Actual'); plt.plot(out.date.tail(120),out.forecast_units.tail(120),label='Forecast'); plt.title('Daily Demand Forecast'); plt.ylabel('Units'); plt.legend(); plt.xticks(rotation=30); plt.tight_layout(); plt.savefig(ROOT/'images/forecast_vs_actual.png',dpi=160); plt.close()
print(metrics)
