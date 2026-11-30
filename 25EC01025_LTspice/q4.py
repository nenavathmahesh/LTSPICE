import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

dft = pd.read_excel(r'C:\Users\mahes\OneDrive\Documents\25EC01025_LTspice\25EC01025_LTspice\Q4_id_vgs_vds_50mV.xlsx')
print(dft.columns.tolist())

fig, ax = plt.subplots(1,
 figsize=(10, 6))
I = [
    'I_D default (A)',
    'I_D ua=ub=0 (A)',
    'I_D vsat x100 (A)'
]

for i in I:
    for v_ds, g in dft.groupby('V_DS (V)'):
        g = g.sort_values('V_GS'
        ' (V)')
        gm = np.gradient(g[i], g['V_GS (V)'])

        idx_max = np.argmax(gm)
        lo = max(idx_max - 3, 0)
        vgs_window = g['V_GS (V)'].iloc[lo:idx_max + 4].values
        id_window = g[i].iloc[lo:idx_max + 4].values

        slope, intercept = np.polyfit(vgs_window, id_window, 1)
        v_t = -intercept / slope
        print(f"{i}: V_DS={v_ds} V, estimated V_T={v_t:.3f} V")

        ax.plot(
            g['V_GS (V)'], 
            g[i],
              linewidth=1,
                label=f'$V_{{DS}}$={v_ds} V, {i} at 1.1 V'
                )

ax.set_title('Transfer_characteristics', fontweight='bold')
ax.set_xlabel('$V_{GS}$ (V)')
ax.set_ylabel('$I_D$ (A)')
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend(fontsize=9)

plt.tight_layout()
plt.savefig('q4_1.1_V.png',
 dpi=300)