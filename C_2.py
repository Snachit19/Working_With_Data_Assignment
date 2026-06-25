import numpy as np

taxi = np.genfromtxt(
    "nyc_taxis.csv",
    delimiter=",",
    skip_header=1
)

trip_distance = taxi[:, 7]
trip_length = taxi[:, 8] / 3600
trip_mph = trip_distance / trip_length

cleaned_taxi = taxi[trip_mph < 100]

mean_distance = cleaned_taxi[:, 7].mean()
mean_length = cleaned_taxi[:, 8].mean()
mean_total_amount = cleaned_taxi[:, 13].mean()

print(mean_distance)
print(mean_length)
print(mean_total_amount)