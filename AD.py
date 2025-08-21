import csv
import os
import shutil
import datetime 
import os.path
from os import path
base_dir='/home/user1/akbari/adsorption'
fr_dir='/Output/System_0'

names = csv.reader(open('{}/cif-files.csv'.format(base_dir)), delimiter=';')
next(names)

base = open('{}/adsorption.input'.format(base_dir)).read()

for row in names:
    name = row[0].replace('.cif.cif', '.cif')
    frname = name.replace(".cif", '')
    file = [i for i in open(base_dir+'/{}/{}.input'.format(frname, frname)).readlines()]
    for i in file:
            if i.startswith('UnitCells'):
                prt_name=i.replace('UnitCells ', '').replace(' ','.').strip()       
    bol = path.exists('{}/{}/{}/output_Framework_0_final_1_1_1_P1_{}_310.000000_100000.data'.format(base_dir,frname,fr_dir,prt_name))
    if bol == True:
      file = [j for j in open('{}/{}/{}/output_Framework_0_final_1_1_1_P1_{}_310.000000_100000.data'.format(base_dir,frname,fr_dir,prt_name)).readlines()]
      for j in file:
            if j.startswith('Simulation finished'):      
             try:shutil.copy(base_data+'/{}/Movies/System_0/Framework_0_final_1_1_1_P1.cif'.format(frname),base_dir+'/{}/Framework_0_final_1_1_1_P1.cif'.format(frname))
                except:print('File Not Found:' ,base_data+'/{}/Movies/System_0/Framework_0_final_1_1_1_P1.cif'.format(frname))
    else :
        with open('{}/report.txt'.format(base_dir), 'a') as out:
                    out.write(frname+ ' Processing not started' + '\n')
                    out.close()     
        print('file not found')
                 
