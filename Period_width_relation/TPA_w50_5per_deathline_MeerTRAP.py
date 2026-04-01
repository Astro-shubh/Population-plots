import matplotlib.pyplot as plt
import numpy as np

#################3 Reading file  ######################
f1=open('table_1.txt','r')
p50=[]
p10=[]
w50=[]
w10=[]
error50=[]
for line in f1:
	s=[r for r in line.split(',')]
	if(s[6]!=''):
		w5=float(s[6])
		if(float(s[7])>-1*float(s[8])):
			error=float(s[7])
		else:
			error=-1.*float(s[8])
		if(error<w5/2.0):
			p50.append(float(s[1]))
			w50.append(float(s[6]))
			error50.append(error)
	if(s[10]!=''):
		p10.append(float(s[1]))
		w10.append(float(s[10]))
print(len(w50))

period_new=[0.532,1.675,0.140,1.103,0.835,0.960]
period_new_w10=[0.140,1.675]
w10_new=[12.9,1.81]
w50_new=[15.5,0.903,5.41,1.52,6.67,7.1]
error_new=np.array([3.6,0.18,0.72,0.36,0.7,1.8])
w50_new=np.array(w50_new)/1.251
w10_new=np.array(w10_new)/1.251

period_timing=[1.675,1.103,1.1698,1.266,1.411,1.566]
riptide_timing=[1.8,2.88,5.4,8.28,8.5,5.4]
error_timing=[0.7,0.7,0.7,0.7,0.7,0.7]

period_death0=[2.597,1.310,2.436,1.368,0.226,12.12,3.313]
w50_death0=[4.9,4.9,7.0,3.5,21.0,1.3,7.0]
w50_death_err0=[0.7,0.7,0.7,0.7,0.7,0.1,0.7]

period_death=[4.4679, 17.4948, 4.8677, 1.654, 1.806, 0.7823, 4.0077]
w50_death=[3.024, 1.044, 0.756, 7.38, 3.49, 8, 2.45]
w50_death_err=[0.36,0.36,0.07, 2, 0.43, 1, 0.7]

#period_death=[4.4679, 17.4948, 4.8677]# 1.654, 1.806, 0.7823]
#w50_death=[3.024, 1.044, 0.756]# 8, 3.6, 8]
#w50_death_err=[0.36,0.36,0.07]# 1, 0.7, 1]


print(len(p50))
p8s = [8.509]
w50_8s = [0.7]
w50_8s_error = [0.3]
#w50_death=np.array(w50_death)/1.16

###### Deciding LBL  ################################
p50=np.array(p50)
p10=np.array(p10)
p=np.array(p50)
w=w50
length=len(w)
line=1.0
percent=0
while(percent<52.):
	k=0
	for j in range(length):
		if(w[j]<line*p[j]**(-0.3)):
			k=k+1
	percentage=100.*float(k)/float(length)
	line=line+0.01
	print(line)
	print(percentage)
	if(percentage>50.0):
		break
p1 = np.arange(min(p50), 7000.0)
LBL=line*p1**(-0.3)
			

###### Plotting  #################################
plt.figure(figsize=(7, 5), dpi=150)
plt.ylim([0.03, 200])
plt.xlabel('Period (s)')
plt.ylabel('W50 (degrees)')
#plt.grid(which='both')
plt.xscale('log')
plt.yscale('log')
#plt.scatter(p,w,c='k',s=10,label='Width measurements from Poseelt et al. 2021')
plt.errorbar(p,w,yerr=error50,fmt='.',alpha=0.2, c='grey',zorder=1)

plt.plot(p1,LBL,ls='dashed',c='k')
#plt.errorbar(period_new, w50_new,error_new,c='k',fmt='o',label='New discoveries by FFA search')
#plt.errorbar(period_new, w50_new,error_new,c='k',fmt='o',label='New discoveries by FFA search')
plt.scatter(period_death, w50_death, c='r', marker='*', s=50, label='MeerTRAP sources', zorder=2)
plt.errorbar(period_death[0], w50_death[0], np.array(w50_death_err)[0], c='r')
plt.errorbar(period_death[1], w50_death[1], np.array(w50_death_err)[1], c='r')
plt.errorbar(period_death[2], w50_death[2], np.array(w50_death_err)[2], c='r')
#plt.errorbar(period_death[3], w50_death[3], np.array(w50_death_err)[3], c='r')
#plt.errorbar(period_death[4], w50_death[4], np.array(w50_death_err)[4], c='r')
#plt.errorbar(period_death[5], w50_death[5], np.array(w50_death_err)[5], c='r')

#plt.errorbar(p8s, w50_8s, w50_8s_error, c='r', fmt='*', label = 'J2144-3933 (8.5 s pulsar)')

plt.scatter(4627.8, 46.6, c='b', marker='s', s=50,  label='GCRT J1745-3009')
plt.scatter(3225.309, 5.4, c='b', marker='P', s=50, label='ASKAP J1935+2148')
plt.scatter(1318.19, 81.94, c='b', marker='p', s=50, label='GPM J1839-10')
plt.scatter(1091.169, 19.79, c='b', marker='*', s=50,  label='GLEAM-X J1627')
plt.scatter(2656.247, 32.5, c='b', marker='o', s=50, label='ASKAP J1832-0911')
plt.scatter(4176, 10,c='b', marker='X',s=50, label='ASKAP J1755-2527')
plt.scatter(7530, 3, marker='s', facecolors='none', edgecolors='blue',s=50, label='ILT J1101+5521')
plt.scatter(10512, 2, marker='D', facecolors='none', edgecolors='blue',s=50, label='GLEAM-X J0704-37')
plt.scatter(421, 2.2, c='b', marker='D',s=50, label='CHIME J0630+25')
plt.scatter(841, 0.2, c='b', marker='^', s=50, label='CHIME J1634+44')
plt.scatter(5472, 118, marker='o', facecolors='none', edgecolors='blue',s=50, label='ASKAP J1448−6856')

plt.scatter(40.91, 3.8, c='k', marker='s', s=50, label='J0311+1402')
plt.scatter(75.88, 1.41, c='k', marker='P', s=50, label='J0901-4046')
plt.scatter(10.412, 36.0, c='k', marker='p', s=50, label='J1710-3452')
plt.scatter(23.53, 0.936, c='k', marker='*', s=50, label='J0250+5854')



plt.errorbar(40.91, 3.8, 0.05, c='k')
plt.errorbar(75.88, 1.41, 0.005, c='k')
plt.errorbar(10.412, 36.0, 0.0, c='k')
plt.errorbar(23.53, 0.936, 0.16, c='k')



plt.legend(ncol=4,fontsize=7.35)
plt.show()
