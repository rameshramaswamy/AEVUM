import pandas as pd
from typing import List
from src.nexus.models.uhs import HealthMetric
import numpy as np
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer



class SignalProcessor:
    @staticmethod
    def smooth_time_series(metrics: List[HealthMetric], freq="1min") -> List[HealthMetric]:
        """
        Fills gaps in wearable data using linear interpolation.
        Essential for training behavioral models.
        """
        if not metrics: return []
        
        # Convert to Pandas for vector processing
        df = pd.DataFrame([m.dict() for m in metrics])
        df.set_index('timestamp', inplace=True)
        
        # Resample and Interpolate
        # 'limit' prevents filling massive gaps (e.g., if watch was off for 8 hours)
        resampled = df.resample(freq).interpolate(method='linear', limit=15)
        resampled.ffill(inplace=True) # Forward fill any remaining categorical metadata
        
        return [HealthMetric(**row) for _, row in resampled.reset_index().iterrows()]
    
    @staticmethod
    def remove_artifacts(metrics: List[HealthMetric], threshold: float = 3.5) -> List[HealthMetric]:
        """
        Uses Modified Z-Score to detect and neutralize sensor artifacts.
        Ensures the AI doesn't reason over 'noise'.
        """
        if len(metrics) < 5: return metrics
        
        values = np.array([m.value for m in metrics])
        median = np.median(values)
        ad = np.abs(values - median)
        mad = np.median(ad)
        
        # Guard against zero MAD
        if mad == 0: return metrics
        
        z_scores = 0.6745 * ad / mad
        
        for i, m in enumerate(metrics):
            if z_scores[i] > threshold:
                m.metadata["artifact"] = True
                m.value = median  # Neutralize with median
        
        return metrics
    
class MLSignalImputer:
    """
    Uses Iterative Imputation (MICE) to fill data gaps based on 
    cross-metric correlations (e.g., predicting missing HRV from HR).
    """
    @staticmethod
    def impute_missing_signals(df: pd.DataFrame) -> pd.DataFrame:
        if df.isnull().sum().sum() == 0:
            return df
            
        # Initialize the ML Imputer
        imputer = IterativeImputer(max_iter=10, random_state=42)
        
        # We impute based on columns like 'heart_rate', 'hrv', 'respiratory_rate'
        imputed_values = imputer.fit_transform(df)
        
        return pd.DataFrame(imputed_values, columns=df.columns, index=df.index)