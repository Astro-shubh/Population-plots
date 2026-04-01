import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from psrqpy import QueryATNF
from astropy import units as u
fig, ax1 = plt.subplots(1, 1, sharex=True, figsize=(8, 6))

#lines of constant brightness temperature
TB = [1e4,1e8,1e12,1e16,1e20,1e24,1e28,1e32,1e36,1e40,1e44,1e48]
x = np.linspace(1e-8,1e12,1000)

for tb in TB:
    plt.plot(x, tb*(x**2)*2.761e-5*1.05025e-13, color='gray', lw=1.3, alpha=0.7,linestyle=':')

# Shade the incoherent region

z = 1.0e+12*2.761*1.05025e-18*x**2
plt.fill_between(x, z, color='#4877BD', alpha=0.3) # paper colour
# plt.fill_between(x, z, color='#FFC286', alpha=0.3) # Tara plot
plt.plot(x, z, color='k', ls='-.')

def plot_source(filename, color, marker):
    d = np.genfromtxt('gach_rud/' + filename, dtype=str, skip_header=1)
    xval = d[:,1].astype(float)*86400.0*d[:,8].astype(float)
    yval = d[:,6].astype(float)*1.05026e-20
    plt.plot(xval, yval, color=color, marker=marker, ls='none')

plt.ylim(1e-11, 1e18)
plt.xlim(1e-6, 1e5)


psrs = np.genfromtxt('gach_rud/psrs_2', dtype=str)
psrs_timescale = psrs[:,4].astype(float)
psrs_lum = psrs[:,5].astype(float)

rrats = np.genfromtxt('gach_rud/rrats_nohead', dtype=str)
rrats_timescale = rrats[:,4].astype(float)
rrats_lum = rrats[:,5].astype(float)

lpps = np.genfromtxt('gach_rud/lpps', dtype=str)
lpps_timescale = lpps[:,0].astype(float)
lpps_lum = lpps[:,1].astype(float)

frbs = np.genfromtxt('gach_rud/frbs_vals_to_plot', dtype=str)
frbs_timescale = frbs[:,1].astype(float)
frbs_lum = frbs[:,0].astype(float)

sgr = np.genfromtxt('tps/sgr1935.txt')
sgr_lum = sgr[:,0]
sgr_timescale = sgr[:,1]


# --------------- GLEAM-X ------------------ #

ulpts = np.genfromtxt('gach_rud/ulpts', dtype=str)
ulpts_timescale = ulpts[:,1].astype(float)
ulpts_lum = ulpts[:,0].astype(float)


# --------------- GPM J1839-10 ------------------ #

#gpm1839 = np.genfromtxt('gach_rud/GPM1829_pulse_table.csv', delimiter=',', dtype=str, skip_header=1)
#gpm1839_fluxdensity_at_freq = gpm1839[:,5].astype(float) # in Jy
#gpm1839_fluence_at_freq = gpm1839[:,7].astype(float) # in Jy s
#gpm1839_pulse_freq = gpm1839[:,4].astype(int) # in MHz
#gpm1839_dist = 5.7 # +/- 2.9 kpc

#filtered_gpm1839_fluence_at_freq = gpm1839_fluence_at_freq[np.where(gpm1839_fluence_at_freq>0)]
#filtered_gpm1839_fluxdensity_at_freq = gpm1839_fluxdensity_at_freq[np.where(gpm1839_fluence_at_freq>0)]
#filtered_gpm1839_pulse_freq = gpm1839_pulse_freq[np.where(gpm1839_fluence_at_freq>0)]

#gpm1839_lum = [filtered_gpm1839_fluxdensity_at_freq[i]*(gpm1839_dist)**2
#               for i in range(len(filtered_gpm1839_fluxdensity_at_freq))] # in Jy kpc^2

#gpm1839_timescale = filtered_gpm1839_pulse_freq*1e-3*(filtered_gpm1839_fluence_at_freq/
#                                                      filtered_gpm1839_fluxdensity_at_freq) # in GHz*s


# --------------- MTP0013 ------------------ #

# MTP0013

# L-band: 13.4 +/- 0.4

# Flux density =  13.4*(2/0.3) = 89.3 mJy
# Error = sqrt((0.4/13.4)^2)*89.3 = 2.7 mJy

# updated flux = 89.3 +/- 2.7 mJy

# UHF: 25.4 +/- 2.1

# Flux density = 25.4*(2/0.3) = 169.3 mJy
# Error =  sqrt((2.1/25.4)^2)*169.3 = 14 mJy

# updated flux = 169.3 +/- 14 mJy

# mtp0013_peak_fluxdensities = np.array([89.3e-3, 169.3e-3]) # in Jy (Lband, Uband) image scaled to beamformed
mtp0013_peak_fluxdensities = np.array([13.4e-3, 25.4e-3]) # in Jy (Lband, Uband) in image

mtp0013_dist = np.average([328e-3, 467e-3]) # average of ymw16 and ne2001 in kpc

# mtp0013_widths = np.array([299e-3, 296e-3]) # in ms (Lband, Uband) in beamformed
mtp0013_widths = np.array([2, 2]) # in secs (Lband, Uband) in image

mtp0013_freq = np.array([1.284, 0.816]) # in GHz

mtp0013_lum = [mtp0013_peak_fluxdensities[i]*mtp0013_dist**2
               for i in range(len(mtp0013_peak_fluxdensities))] # in Jy kpc^2

mtp0013_timescale = mtp0013_freq*mtp0013_widths # in GHz s


# --------------- J1935+2148 ------------------ #

# ASKAP source with MKT

sgr1835_dist = np.average([4.3, 5.4]) # Mean ofa NE2001 and YMW16 distances


# flux_density_MKT_images = [2.959e-3, 1.122e-3] # in Jy from Overleaf
flux_density_MKT_images = [9.0e-3, 2.9e-3] # in Jy from Overleaf
widths_beamformed_pulses = [370e-3, 370e-3] # in seconds
tint_imaging = 2 # in seconds
mkt_freq = 1.284 # GHz

mkt_peak_fluxdensities = [flux_density_MKT_images[i] * (tint_imaging/widths_beamformed_pulses[i])
                       for i in range(len(flux_density_MKT_images))]

mkt1835p2148_lum = [flux_density_MKT_images[i]*np.mean(sgr1835_dist)**2
               for i in range(len(flux_density_MKT_images))] # in Jy kpc^2
mkt1835p2148_timescale = mkt_freq*np.array([2,2]) # in GHz s

# ASKAP source with ASKAP

#pulses = pd.read_csv('../Emil/lc_original.csv')
#ASKAP_peak_fluxdensities = np.array(pulses.loc[(pulses['tindex'] > 0)
#                                             & (pulses['telescope'] == 'ASKAP'), 'flux']) # in mJy

#print("Mean peak flux density in ASKAP images =", np.average(ASKAP_peak_fluxdensities))

#tint_spans = np.array([1, 1, 5, 3, 2, 1, 1, 1, 2, 1, 2, 4, 2, 6, 2, 1]) # in number of integrations
#askap_freq = 887.5*1e-3 # in GHz


#askap1835p2148_timescale = askap_freq*tint_spans*10 # in GHz s

#askap1835p2148_lum = [ASKAP_peak_fluxdensities[i]*1e-3*np.mean(sgr1835_dist)**2
#               for i in range(len(ASKAP_peak_fluxdensities))] # in Jy kpc^2


# ---------------------- Make the plots ------------------- #

fs = 13

plt.loglog(psrs_timescale, psrs_lum, color='#908F8F', marker='.', ls='None')
plt.text(0.005,287,'RRATs', color='k', fontweight='bold', fontsize=fs)
plt.loglog(rrats_timescale, rrats_lum, color='k', marker='x', ls='None')
plt.text(1e-4,1e-6,'Pulsars', color='#908F8F', fontweight='bold', fontsize=fs)

#plt.loglog(misc_timescale, misc_lum, color='#A41515',  marker='.', ls='None')

plt.loglog(frbs_timescale, frbs_lum, color='#6C61C8',  marker='.', ls='None')
plt.text(1e-4,1e9,'Fast Radio Bursts', color='#6C61C8', fontweight='bold', fontsize=fs)

#plot_source('Gosia_AGN_QSO_Blazar_TDE2', '#35A415', '.')
#plt.text(3e2,1e16,'AGN/Blazar/QSO', color='#35A415', fontweight='bold', fontsize=fs)

#plot_source('Gosia_SN2', '#E10EAE', '.')
#plt.text(1e6,1e5,'Supernovae', color='#E10EAE', fontweight='bold', fontsize=fs)

#plot_source('Gosia_XRB2', '#287040', '.')
#plt.text(1e7,1e3,'X-ray binaries', color='#287040', fontweight='bold', fontsize=fs)

#plot_source('Gosia_Novae2', '#7E0EE1', '.')
#plt.text(3e7,1e1,'Novae', color='#7E0EE1', fontweight='bold', fontsize=fs)

#plot_source('Gosia_RSCVn2', '#E1640E', '.')
#plt.text(5e5,2e-4,'RSCVn/Algols', color='#E1640E', fontweight='bold', fontsize=fs)

plot_source('Gosia_flare_stars2', '#A41515', '.')
plt.text(0.5,1e-9,'Flare Stars/Brown Dwarfs', color='#A41515', fontweight='bold', fontsize=fs)

plot_source('Gosia_MagCV2', '#1550A4', '.')
plt.text(1e1,1e-5,'Magnetic CV', color='#1550A4', fontweight='bold', fontsize=fs)

plt.loglog(sgr_timescale, sgr_lum, color='y', marker='s', ms=4, ls='None')
plt.text(2e-3,1e6,'SGR 1935+2154', color='y', fontweight='bold', fontsize=fs)


# ----------------------------- GCRT and ULPMS -----------------------------

#plt.plot(200, 200, color='#54086B', marker='d', ms=6, label='GCRT J1745', ls='None')

#plt.plot(gpm1839_timescale, gpm1839_lum, color='#FC9918', marker='o', ms=4, ls='None', label='GPM J1839-10')

#plt.plot(mkt1835p2148_timescale, mkt1835p2148_lum, color='#A91079', marker='*', ms=10, ls='None',
#         label='MKT J1935+2148')

#plt.plot(askap1835p2148_timescale, askap1835p2148_lum, color='r', marker='s', ms=4, ls='None',
#         label='ASKAP J1935+2148')

plt.plot(ulpts_timescale, ulpts_lum, color='r', marker='+',ls='None', ms=10)
plt.text(1.0,7500,'Ultra Long Period Transients \n                (ULPTs)', color='r', fontweight='bold', fontsize=fs)
plt.plot(lpps_timescale, lpps_lum, color='b', marker='*',ls='None', ms=15)
plt.text(0.01,0.0001,'Long Period Pulsars \n         (LPPs)', color='b', fontweight='bold', fontsize=fs)

#plt.plot(mtp0013_timescale, mtp0013_lum, color='c', marker='^',ls='None', ms=7, label='PSR J0901-4046')

plt.fill_betweenx([1e-11, 1e18],x1=0.005,x2=500.0,color='y', alpha=0.2)

plt.xlabel(r'$\nu$.W (GHz s)', fontsize=15)
plt.ylabel(r'Specific Luminosity (L$_{\nu}$) [Jy kpc$^{2}$]', fontsize=15)


# add TB labels
# # plt.text(5e-9,1e12,r'$10^{44}$ K',rotation=30,color='k',alpha=0.3)
# plt.text(1.5e-6,1e9,r'$10^{40}$ K',rotation=30,color='k',alpha=0.3)
# plt.text(5e-6,1e6,r'$10^{36}$ K',rotation=30,color='k',alpha=0.3)
# plt.text(1.5e-5,1e3,r'$10^{32}$ K',rotation=30,color='k',alpha=0.3)
plt.text(3e0,1e13,r'$10^{28}$ K',rotation=40,color='k',alpha=0.3, fontsize=fs)
# plt.text(1.5e-4,1e-3,r'$10^{24}$ K',rotation=30,color='k',alpha=0.3)
plt.text(6e2,3e9,r'$10^{20}$ K',rotation=40,color='darkgray', fontsize=fs)
# plt.text(2e-2,1e-7,r'$10^{16}$ K',rotation=30,color='k',alpha=0.3)
plt.text(1e4,1e4,r'$10^{12}$ K',rotation=40,color='darkgray', fontsize=fs)


plt.tight_layout()

plt.show()
