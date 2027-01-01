monnaie  =int(input("entre la monnaie: "))

reste1 = monnaie // 50
print(f"Billets de 50 :{reste1}")
reste = monnaie - (50* reste1 )

reste1= reste // 20
print(f"Billets de 20 :{reste1}")
reste = reste - (20* reste1 )

reste1 = reste // 10
print(f"Pièces de 10:{reste1}")
reste = reste - (10* reste1 )

reste1= reste // 5
print(f"Pièces de 5 :{reste1}")
reste = reste - (5* reste1 )

reste1 = reste // 2
print(f"Pièces de 2 :{reste1}")
reste = reste - (2* reste1 )

reste1 = reste // 1
print(f"Pièces de 1 :{reste1}")
reste = reste - (1 * reste1 )


