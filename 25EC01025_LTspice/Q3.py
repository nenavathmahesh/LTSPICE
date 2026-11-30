import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np
file_path=r'C:\Users\mahes\OneDrive\Documents\25EC01025_LTspice\25EC01025_LTspice\Q3_id_vgs_p.xlsx'
df=pd.read_excel(file_path)
print(df.columns)
plt.figure(1,figsize=(10,6))
for v_gs,group in df.groupby('V_GS (V)'):
    plt.plot(group['V_DS (V)'], group['I_D (mA)'],linewidth=0.5,label=f'$V_{{GS}}$={v_gs} V')
plt.title('MOSFET OUTPUT CHARACTERISTICS ($I_D$ vs $V_{DS}$)', fontsize=14, fontweight ='bold', pad=15)
plt.xlabel('Drain-to-source voltage,$V_{ds}$ (V)',fontsize=12,labelpad=10)
plt.ylabel('Drain Current,$I_D$ (mA)',
           fontsize=12,labelpad=10)
plt.legend(title='Gate-Source voltage', title_fontsize='11',
           loc='upper left',fontsize='10')
plt.grid(True,linestyle='--',alpha=0.6)
plt.tight_layout()
plt.savefig('q3_id_vds.png',dpi=300)

plt.figure(2,figsize=(10,6))
for v_gs,group in df.groupby('V_GS (V)'):
    v_ds=group['V_DS (V)'] 
    i_d=group['I_D (mA)']
    did_dvds =np.gradient(i_d,v_ds)
    plt.plot(v_ds,did_dvds,linewidth=0.5,label=f'$V_{{GS}}$={v_gs} V')
    
    plt.title('Diferrential_output_conductance $g_d=dI_D/dV_{DS}$', fontsize=14,fontweight='bold', pad=15)
    plt.xlabel('Drain-to-Source Voltage,$V_{DS}$ {V}',fontsize=12,labelpad=10)
    plt.ylabel('Conductance,$g_d$ (mS)',fontsize=12,labelpad=10)
    plt.legend(title='Gate-Source Voltage',loc='upper right',fontsize='10')
    plt.grid(True,linestyle='--',alpha=0.6)
    plt.tight_layout()
    plt.savefig('Q3_OUTCONDUCTANCE.png',dpi=300)

