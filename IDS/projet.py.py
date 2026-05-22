import numpy as np   

def afficher():
  print ("hello world")
afficher()

user =[9,"amine","ali","hamdi",8,9] #list can have not the same type
for i in user:
  if ("amin" in user):
    print("exist")
  elif(len(user)< 9 ):
    print(len(user))
  else:
   print("not exist")
mystr ="programming language"
print(mystr[0])
print(mystr[1:3])
print(mystr[5:-2])

print(mystr.upper())
print(mystr + " rahal")
age=25 
print("age in octal is %x" %age)
print(mystr[1:3])


packet_sizes = np.array([60, 60, 1500, 1500, 1500, 60])

print("Moyenne :", packet_sizes.mean())#Moyenne : 780.0
#Max : 1500
#Min : 60
print("Max :", packet_sizes.max())
print("Min :", packet_sizes.min())
user.append(5)
print(user[1:3]) #['ali', 'hamdi'] ,#count nombre des accurance dans list
print(user.count(9)) #2
list2=list(range(5))#[0, 1, 2, 3, 4]
print(list2)
print(max(list2)) #4
remise=0
#montant=int(input("donne votre montant \n"))
#if (montant<1000):
#  remise=montant*0.10
#else:
  #remise=montant*0.20
#print(remise)
#if (montant>500) : print("hi")
i#=0
#while (i<10):
  #print("hello")
  #i+=1

for letter in 'python':
  print("les lette de cette mot est :" , letter)
  
for num in range(5): 
  print(num)#0--5

for num in range(1,5):
  print(num)#1--4

for num in range(1,6,2):
  print(num)#1-3-5 affichage avec pas =2
trafic_ip={"192.168.1.1":10, "192.168.1.12": 8, "matiere":["maths","ph","fr"]}
for key,value in trafic_ip.items():
  print(key,value)

nombre = 10
while nombre>0:
  print(nombre)
  nombre-=1

  if nombre==5:
    break

print("nombre")

tuple1=(10,20)
print(tuple1[0])#10
#tuple1[0]=20
#print(tuple1[0])#tuple non modifiable comme list ,utiliser pour des valeur fixe
print(trafic_ip["192.168.1.1"])#10
#del trafic_ip #permet de supprimer le dictionnaire
trafic_ip["protocole"]="tcp"# ajouter des key au dictionnaire
trafic_ip["nombre d'adresse"]=8
print(trafic_ip)
"""
traffic = {} 

ips = ["192.168.1.1", "192.168.1.2", "192.168.1.1"]

for ip in ips:
    traffic[ip] = traffic.get(ip, 0) + 1

print(traffic)
les key dans le dictionnaire il faut etre unique
"""
print(trafic_ip.keys())
print(trafic_ip.values())
print(trafic_ip.items())

trafic_ip["matiere"].append('sport')#ajout un elem dans un list dans dict
print(trafic_ip.get("matiere")) #methode get pour recupérer des valeur dans dict
"""
En Python, les variables sont des références vers des objets.
Une réaffectation crée un nouvel objet et change la référence.
Une modification d’un objet mutable conserve le même id.
Les objets ne changent jamais d’id
*Les variables changent de référence
"""
def info(name,age=35):
  print ("votre nom:" , name)
  print ("votre age:" , age)
  return
info("oussama") #ici l'ors d'appelle de fontion appeler default argument
info("mounir" , 50)

sum = lambda arg1,arg2:arg1+arg2

print("le somme egale:", sum(10,20))#30 anounymous function 

traffic = [10, 12, 11, 80, 9, 100]

anomalies = list(filter(lambda x: x > 50, traffic))#map, filter ou sorted.
print(anomalies)

#global variable/ local variable

total=0
def sum(a,b):
  total=a+b
  print("le resultat est :" ,total)#local variable 4
sum(2,2)
print("total",total)#glaboal total 0

#utilisation des module(fichier contient des fct des code reutilisable) importé dans le main
"""📁 module traffic_analyzer.py
def detect_anomaly(traffic, threshold):
    return [t for t in traffic if t > threshold]

📁 main.py
from traffic_analyzer import detect_anomaly

traffic = [10, 12, 80, 11]
print(detect_anomaly(traffic, 50))
pour importer pachage from .fact import sum(fonction)
puis utilisé sum dans le code 
from mypackage(dossier contient des fichier et les fichier contient des fct)
from mypackage
fact=mypackage.fact(5)=>appelle d'une fct fact
"""