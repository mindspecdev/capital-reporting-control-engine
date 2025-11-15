import pandas as pd
import numpy as np

class ReconEngine:
    def __init__(self, config):
        self.keys = config['matching_keys']
        self.tolerance = config['tolerance']

    def run(self, internal_df, external_df):
        # Professional Outer Join with indicator
        merged = pd.merge(
            internal_df, external_df, 
            on=self.keys, how='outer', 
            suffixes=('_INT', '_EXT'), indicator='RECON_STATUS'
        )
        
        # Vectorized Variance Calculation
        merged['VARIANCE'] = (merged['NOTIONAL_AMT_INT'] - merged['NOTIONAL_AMT_EXT']).fillna(0)
        merged['HAS_BREAK'] = merged['VARIANCE'].abs() > self.tolerance
        
        return merged