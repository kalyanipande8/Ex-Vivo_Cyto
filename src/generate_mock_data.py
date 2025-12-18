import pandas as pd
import numpy as np
import os

def generate_mock_data(output_path='data/raw/cytokine_data.csv'):
    np.random.seed(42)
    
    n_donors = 20
    conditions = ['Unstimulated', 'LPS', 'PHA', 'Anti-CD3/CD28', 'R848', 'Poly(I:C)', 'Pam3CSK4']
    cytokines = [f'Cytokine_{i}' for i in range(1, 151)]
    
    # Rename a few for realism
    key_markers = ['IL-6', 'TNF-alpha', 'IFN-gamma', 'IL-1beta', 'IL-10']
    for i, marker in enumerate(key_markers):
        cytokines[i] = marker
        
    data = []
    
    for donor in range(1, n_donors + 1):
        donor_id = f'D{donor:03d}'
        base_levels = np.random.lognormal(mean=2, sigma=0.5, size=len(cytokines))
        
        for condition in conditions:
            # Base response
            response = base_levels * np.random.normal(1, 0.1, size=len(cytokines))
            
            # Specific effects
            if condition == 'LPS':
                # Increase inflammatory markers by ~18-25%
                idx_il6 = cytokines.index('IL-6')
                idx_tnf = cytokines.index('TNF-alpha')
                response[idx_il6] *= 1.20  # 20% increase
                response[idx_tnf] *= 1.18  # 18% increase
                
            elif condition == 'PHA':
                # General T cell activation
                idx_ifn = cytokines.index('IFN-gamma')
                response[idx_ifn] *= 1.5
                
            row = {
                'DonorID': donor_id,
                'Condition': condition
            }
            row.update(dict(zip(cytokines, response)))
            data.append(row)
            
    df = pd.DataFrame(data)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    df.to_csv(output_path, index=False)
    print(f"Mock data generated at {output_path}")
    print(f"Shape: {df.shape}")

if __name__ == "__main__":
    generate_mock_data()
