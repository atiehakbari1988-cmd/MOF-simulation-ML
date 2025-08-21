import csv
import os

names = csv.reader(open('cif-files.csv'), delimiter=';')
next(names)

base = open('simulation.input').read()

for row in names:
    name = row[0].replace('.cif.cif', '.cif')
    adad = row[1]
    frname = name.replace(".cif", '')
    units = []
    file = [i for i in open("/home/user1/cifs/"+name).readlines() if i]
    for i in file:
        if i.startswith('_cell_length'):
            n = float(i.split()[1])
            n = 26 / n
            if 0.5 > n - int(n) > 0:
                n += 0.5
            n = round(n)
            units.append(str(int(n)))
    try:os.mkdir('/home/user1/akbari/5/{}'.format(frname))
    except:pass
    os.chdir('/home/user1/akbari/5/{}'.format(frname))
    with open('/home/user1/akbari/5/{}/{}.input'.format(frname, frname), 'w') as out:
        out.write(base.format(frname, ' '.join(units), adad))
        out.close()        
    os.system('qsub /share/apps/bin/rassub.job /home/user1/akbari/5/{}/{}.input'.format(frname, frname))
    print(frname, 'done')

