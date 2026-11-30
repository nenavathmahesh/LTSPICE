import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt

dft =pd.read_excel(r'C:\Users\mahes\OneDrive\Documents\25EC01025_LTspice\25EC01025_LTspice\Q5_id_vgs_rdsw.xlsx')
df =pd.read_excel(r'C:\Users\mahes\OneDrive\Documents\25EC01025_LTspice\25EC01025_LTspice\Q5_id_vds_rdsw.xlsx')
print(dft.columns)
print(df.columns)

fig, ax=plt.subplots(1,2,
figsize=(16,6))

# left: Id vs Vgs
for RDSW, d in dft.groupby('RDSW (ohm.um)'):
  for v_ds,g in d.groupby('V_DS (V)'):
    g=g.sort_values('V_GS (V)')
    gm=np.gradient(g['I_D (A)'],g['V_GS (V)'])
    idx_max=np.argmax(gm)
    lo=max(idx_max-3,0)
    vgs_window=g['V_GS (V)'].iloc[lo : idx_max+4].values
    id_window=g['I_D (A)'].iloc[lo:idx_max+4].values
    slope,intercept=np.polyfit(vgs_window,id_window,1)
    v_t=-intercept /slope
    print(f"For RDSW={RDSW} ohm.um, V_DS={v_ds} V, Estimated V_T={v_t:.3f} V")

    ax[0].plot(g['V_GS (V)'],g['I_D (A)'],linewidth=1,label=f'$V_{{DS}}$={v_ds} V when RDSW={RDSW} ohm.um')

ax[0].set_title('TRANSFER_CHARACTERISTICS changing RDSW',fontweight='bold')
ax[0].set_xlabel('$V_{GS}$ (V)')
ax[0].set_ylabel('$I_D$ (A)')
ax[0].grid(True,linestyle='--',alpha=0.6)
ax[0].legend(fontsize=9)

# right: Id vs Vds
for RDSW,dft2 in df.groupby('RDSW (ohm.um)'):
  for v_gs,group in dft2.groupby('V_GS (V)'):
      ax[1].plot(
      group['V_DS (V)'],
      group['I_D (A)'],
      linewidth=0.5,
      label=f'$V_{{GS}}$={v_gs} V when RDSW={RDSW} ohm.um'
      )
ax[1].set_title(
   'MOSFET OUTPUT CHARACTERISTICS ($I_D$ vs $V_{DS}$)',
          fontsize=14, 
          fontweight ='bold',
            pad=15
            )
ax[1].set_xlabel(
   'Drain-to-source voltage,$V_{ds}$ (V)',
   fontsize=12,
   labelpad=10
   )
ax[1].set_ylabel(
   'Drain Current,$I_D$ (A)',
   fontsize=12,
   labelpad=10)
ax[1].legend(
   title='Gate-Source voltage',
     title_fontsize='11',
     loc='upper left',
     fontsize='10'
     )
ax[1].grid(True,linestyle='--',alpha=0.6)

plt.tight_layout()
plt.savefig(
'q5RDSW_id_vgs_id_vds.png',
dpi=300
)