import mysql.connector as c
con=c.connect(host='localhost',username='root',password='ok@89',database='v-care')
cursor=con.cursor()

query1="select sex from hospital"
cursor.execute(query1)
data_sex=cursor.fetchall()
def sexg(data_sex):
    m,f,r=0,0,0
    for i in data_sex:
        if i==('Male',):
            m+=1
        elif i==('Female',):
            f+=1
        elif i==('Rather not say',):
            r+=1
    return m,f,r
w=sexg(data_sex)
w=list(w)


query2="select age from hospital"
cursor.execute(query2)
data_age=cursor.fetchall()
def ageg(data_age):
    a,b,d,e,g,h,j,k,l,n,o=0,0,0,0,0,0,0,0,0,0,0
    for z in data_age:
        if z==('0',) or z==('1',) or z==('2',) or z==('3',) or z==('4',) or z==('5',) or z==('6',) or z==('7',) or z==('8',) or z==('9',) or z==('10',):
            a+=1
        elif z==('11',) or z==('12',) or z==('13',) or z==('14',) or z==('15',) or z==('16',) or z==('17',) or z==('18,') or z==('19',) or z==('20',):
            b+=1
        elif z==('21',) or z==('22',) or z==('23',) or z==('24',) or z==('25',) or z==('26',) or z==('27',) or z==('28',) or z==('29',) or z==('30',):
            d+=1
        elif z==('31',) or z==('32',) or z==('33',) or z==('34',) or z==('35',) or z==('36',) or z==('37',) or z==('38',) or z==('39',) or z==('40',):
            e+=1
        elif z==('41',) or z==('42',) or z==('43',) or z==('44',) or z==('45',) or z==('46',) or z==('47',) or z==('48',) or z==('49',) or z==('50',):
            g+=1
        elif z==('51',) or z==('52',) or z==('53',) or z==('54',) or z==('55',) or z==('56',) or z==('57',) or z==('58',) or z==('59',) or z==('60',):
            h+=1
        elif z==('61',) or z==('62',) or z==('63',) or z==('64',) or z==('65',) or z==('66',) or z==('67',) or z==('68',) or z==('69',) or z==('70',):
            j+=1
        elif z==('71',) or z==('72',) or z==('73',) or z==('74',) or z==('75',) or z==('76',) or z==('77',) or z==('78',) or z==('79',) or z==('80',):
            k+=1
        elif z==('81',) or z==('82',) or z==('83',) or z==('84',) or z==('85',) or z==('86',) or z==('87',) or z==('88',) or z==('89',) or z==('90',):
            l+=1
        elif z==('91',) or z==('92',) or z==('93',) or z==('94',) or z==('95',) or z==('96',) or z==('97',) or z==('98',) or z==('99',) or z==('100',):
            n+=1
        else:
            o+=1
    return a,b,d,e,g,h,j,k,l,n,o
v=ageg(data_age)
v=list(v)

query3="select disease from hospital"
cursor.execute(query3)
data_disease=cursor.fetchall()
def diseaseg(data_disease):
    p,q,s,t,bb,aa=0,0,0,0,0,0
    for y in data_disease:
        if y==('Hypertension',):
            p+=1
        elif y==('Diabetes',):
            q+=1
        elif y==('Arthritis',):
            s+=1
        elif y==('Asthma',):
            t+=1
        elif y==('Dengue Fever',):
            bb+=1
        else:
            aa+=1
    return p,q,s,t,bb,aa
u=diseaseg(data_disease)
u=list(u)