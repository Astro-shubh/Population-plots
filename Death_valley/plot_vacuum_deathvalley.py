import matplotlib.pyplot as plt
import numpy as np
f=open("name_p_pdot.txt","r")
names = []
p0=[]
p1=[]
for line in f:
	s=[r for r in line.split()]
	names.append(str(s[0]))
	p0.append(float(s[1]))
	p1.append(float(s[2]))
P0=np.arange(0.02,100,0.1)

rrat_data = np.loadtxt("rratalog2.csv",delimiter=",", dtype=str)
str_pdot = rrat_data[:, 10][1:]
str_p = rrat_data[:, 8][1:]
print(str_pdot)
P_rrat = []
P_dot_rrat = []
for i in range(len(str_pdot)):
	if str_pdot[i] != '--':
		P_rrat.append(float(str_p[i]))
		P_dot_rrat.append(float(str_pdot[i]))

magnetar_data = np.genfromtxt("Magnetarlog.csv", 
                              delimiter=",", 
                              dtype=str, 
                              usecols=(1, 4), 
                              filling_values='',
                              loose=True, 
                              invalid_raise=False)

# 2. Extract the strings (skipping header if necessary)
# If your file has a header, keep the [1:], otherwise use [:]
str_p = magnetar_data[1:, 0]
str_pdot = magnetar_data[1:, 1]

P_mag = []
P_dot_mag = []

# 3. Convert to float if not empty
for i in range(len(str_pdot)):
    # Check if both fields have data and aren't just whitespace
    if str_pdot[i].strip() != '' and str_p[i].strip() != '':
        try:
            P_mag.append(float(str_p[i]))
            P_dot_mag.append(float(str_pdot[i]))
        except ValueError:
            # This skips rows where the data might be 'None' or non-numeric strings
            continue


def get_pdot_from_age(P, age_years):
    # tau = P / (2 * Pdot) => Pdot = P / (2 * tau)
    # Convert years to seconds
    age_sec = age_years * 365.25 * 24 * 3600
    return P / (2 * age_sec)

def get_pdot_from_B(P, B_gauss):
    # B = 3.2e19 * sqrt(P * Pdot) => Pdot = (B / 3.2e19)^2 / P
    return (B_gauss / 3.2e19)**2 / P

def deathline1(period, C):
	return 1.0e-15*((2/(5.0*C))*period**(9.0/14.0))**(14.0/4.0)

Periods = [1.811, 2.597, 2.497, 1.224, 1.216, 1.310, 4.237, 1.872, 3.314, 1.121, 1.091, 2.088, 1.085, 1.830, 2.058, 1.227, 8.509, 12.122]
P_dots = [1.516e-16, 3.911e-17, 2.1e-16, 2.67e-17, 1e-17, 3.47e17,4.30e-16,1.4e-17,1.4e-16,2.5e-17,4.11e-17,1.767e-16, 3.29e-17, 1.31e-16, 1.39e-16, 1.47e-17,4.96e-16,13.0e-15]
Ncompo = [2,2,2,1,2,3,1,2,2,2,3,1,3,3,1,2,1,2]

Ncompo = np.array(Ncompo)

p_1c = [1.2247, 4.237, 0.4584, 0.3545, 0.5605, 2.0888, 2.0583, 8.5098, 0.5358]
p1_1c = [2.6e-17, 4.3e-16, 5.2e-19, 2.0e-18, 5.0e-18, 1.76e-16, 1.39e-16, 4.96e-16, 8.7e-18]

p_1c_flat = [4.237, 0.4584]
p1_1c_flat = [4.3e-16, 5.2e-19]

p_1c_shoulder = [1.2247, 0.4584, 0.5605, 0.5358]
p1_1c_shoulder = [2.6e-17, 5.2e-19, 5.0e-18, 8.7e-18]

p_2c = [1.8115, 2.497, 0.1956, 1.2169, 0.3456, 0.1456, 1.1219, 0.9541, 0.832, 0.6938, 1.2272, 2.5970, 1.8729, 3.3140, 12.1225]
p1_2c = [1.51e-16, 2.1e-16, 6.8e-19, 1e-17, 5.4e-19, 1.1e-19, 2.5e-17, 2e-17, 1.8e-17, 9.9e-18, 1.47e-17, 3.9e-17, 1.4e-17, 1.4e-16, 1.3e-14]

p_3c = [0.2569, 1.0910, 1.0855, 1.3108]
p1_3c = [7.6e-19, 4.1e-17, 3.3e-17, 3.4e-17]

ages = [1e5, 1e7, 1e9, 1e11] # in years
fields = [1e10, 1e11, 1e12, 1e13, 1e14] # in Gauss

P_turner = [4.4679, 3.0335, 1.7608, 1.8709, 1.5165, 2.0319, 5.309, 1.299]
Pdot_turner = [6.726e-15, 5.601e-15, 0.593e-15, 6.97e-15, 0.22e-15, 4.13e-15, 23.7e-15, 0.47e-15]

P_new = [1.65439, 1.8065, 2.9409, 2.1953]
Pdot_new = [2.938e-15, 1.599e-13, 2.405e-15, 1.289e-15]

P_up = [2.1953]
Pdot_up = [1.289e-15]

P_xdins = [7.05, 10.31, 9.42, 11.37, 3.45, 8.39]
Pdot_xdins = [29.7e-15, 112e-15, 41e-15, 55e-15, 28e-15, 140e-15]

size = np.square(np.array(Ncompo))
fig, ax = plt.subplots(figsize=(6, 6))
plt.rcParams.update({'font.size': 9})
#plt.grid(alpha=0.5,which='both')
ax.set_xscale('log')
ax.set_yscale('log')
ax.set_xlabel('Period(s)')
ax.set_ylabel('Period derivative')
ax.set_xlim(0.08,30.0)
ax.set_ylim(8e-20, 2e-10)
ax.scatter(p0,p1,s=1,c='k', alpha=0.3)
ax.scatter(P_rrat, P_dot_rrat, marker='*', facecolor='none', edgecolor='b', s=100, alpha=0.4, label='RRATs')
#ax.scatter(P_turner, Pdot_turner, marker='*', facecolor='none', edgecolor='g', s=100, label='MeerTRAP RRATs (previously published)')
ax.scatter(P_turner, Pdot_turner, marker='*', facecolor='none', c='b', s=100, label='MeerTRAP RRATs (previously published)')
ax.scatter(P_new, Pdot_new, marker='*', c='g', s=130, label='MeerTRAP RRATs (this work)')
ax.errorbar(P_up, Pdot_up, yerr=9e-16, uplims=1, c='g')
ax.scatter(P_mag, P_dot_mag, c='r', marker='*', alpha=0.5, label='Magnetars')
ax.scatter(P_xdins, Pdot_xdins, c='k', marker='^', s=70, alpha=0.5, label='XDINS')
ax.fill_between(P0, deathline1(P0,1.0), deathline1(P0,2.8), alpha=0.3, label='Death valley')
for age in ages:
    pdots = get_pdot_from_age(P0, age)
    exp = int(np.log10(age))
    ax.plot(P0, pdots, color='gray', linestyle='--', alpha=0.6, lw=0.8)
    # Label the line at the end
    plt.text(P0[130], pdots[130], rf"$10^{{{exp}}}$ years", 
             color='gray', fontsize=10, 
             rotation=15, rotation_mode='anchor',
             va='bottom', ha='left', clip_on=True)
#    ax.text(P0[-1], pdots[-1], f' {age:.0e} yr', color='gray', fontsize=8, va='center')

# Add B-field Lines
for B in fields:
    pdots = get_pdot_from_B(P0, B)
    exp = int(np.log10(B))
    ax.plot(P0, pdots, color='blue', linestyle=':', alpha=0.4, lw=0.8)
    plt.text(P0[1], pdots[1], rf"$10^{{{exp}}}$ G", 
             color='b', fontsize=10, 
             rotation=-20, rotation_mode='anchor',
             va='bottom', ha='left', clip_on=True)
#    ax.text(P0[0], pdots[0], f' {B:.0e} G', color='blue', fontsize=8, ha='right')
plt.legend(loc='lower right')
plt.show()
#plt.scatter(p_1c, p1_1c, marker='*', c='r', s=20, label='One distinct component')
#plt.scatter(p_1c_flat, p1_1c_flat, marker='+', c='m', s=70, linewidths=0.5, label='Flat position angle')
#plt.scatter(p_1c_shoulder, p1_1c_shoulder, marker='x', c='m', linewidths=0.5, s=50, label='Shoulders in profile')
#plt.scatter(p_2c, p1_2c, marker='*', c='b', s=20, label='Two distinct components')
#plt.scatter(p_3c, p1_3c, marker='*', c='g', s=30, label='Three distinct components')
#plt.legend(loc=2)
#plt.savefig('Vacuum_gap_deathvalley.png')


