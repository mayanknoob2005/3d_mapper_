# Comment placed before import statements
import matplotlib.pyplot as plt
import csv
from mpl_toolkits.mplot3d import Axes3D

# Read points from the specified CSV file
def read_points(filename):
    points = []
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)  # Use DictReader to access specific columns by name
        for row in reader:
            try:
                # Extract altitude, longitude, and latitude as floats
                altitude = float(row['altitude'])
                longitude = float(row['longitude'])
                latitude = float(row['latitude'])
                points.append((longitude, latitude, altitude))
            except ValueError:
                # Skip invalid rows
                continue
    return points

# Plot the path in 3D
def plot_3d_path(filepath):
    points = read_points(filepath)
    if not points:
        print("No valid points found in the file.")
        return
    x_coords, y_coords, z_coords = zip(*points)  # Separate longitude, latitude, and altitude
    
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Plot the path
    ax.plot(x_coords, y_coords, z_coords, color='red', linewidth=2, marker='o')
    ax.set_title("3D Path Connecting Points")
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.set_zlabel("Altitude")
    
    plt.show()

# File path to the points data
file_path = "/Users/falk0r/Desktop/3D_map/city_points_data.csv"

# Plot the 3D path
plot_3d_path(file_path)