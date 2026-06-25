import numpy as np

taxi = np.genfromtxt(
    "nyc_taxis.csv",
    delimiter=",",
    skip_header=1
)
jfk = taxi[taxi[:, 5] == 2]
jfk_count = jfk.shape[0]

laguardia = taxi[taxi[:, 5] == 3]
laguardia_count = laguardia.shape[0]
newark = taxi[taxi[:, 5] == 5]
newark_count = newark.shape[0]

if jfk_count > laguardia_count and jfk_count > newark_count:
    busiest_airport = "jfk"
elif laguardia_count > jfk_count and laguardia_count > newark_count:
    busiest_airport = "laguardia"
else:
    busiest_airport = "newark"

print(jfk_count)
print(laguardia_count)
print(newark_count)
print(busiest_airport)