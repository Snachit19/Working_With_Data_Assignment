import numpy as np

taxi = np.genfromtxt(
    "nyc_taxis.csv",
    delimiter=",",
    skip_header=1
)
taxi_copy = taxi.copy()

taxi_copy[1066, 5] = 1

taxi_copy[:, 0] = 16

trip_distance_mean = taxi_copy[:, 7].mean()

taxi_copy[550, 7] = trip_distance_mean
taxi_copy[551, 7] = trip_distance_mean

rows_550_551 = taxi_copy[[550, 551]]

print(rows_550_551)