# Comment placed before import statements
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from shapely.geometry import Polygon  # Import Polygon class for creating a rectangle
import csv

# Read the CSV file containing the building data
data = pd.read_csv("city_buildings_data.csv")

# Function to extract the coordinates of the building base (rectangle) and plot the 3D cuboid
def plot_building_3d(longitude, latitude, breadth, length, height, ax, label):
    # Create a rectangular base using longitude, latitude, breadth, and length
    base_coords = [
        (longitude, latitude),  # Bottom-left corner
        (longitude + length, latitude),  # Bottom-right corner
        (longitude + length, latitude + breadth),  # Top-right corner
        (longitude, latitude + breadth)  # Top-left corner
    ]
    base_polygon = Polygon(base_coords)
    coords = np.array(base_polygon.exterior.coords)
    
    vertices = [
        list(zip(coords[:, 0], coords[:, 1], np.zeros(len(coords)))),  # Base vertices at z=0
        list(zip(coords[:, 0], coords[:, 1], np.full(len(coords), height)))  # Top vertices at the given height
    ]
    
    faces = []
    for i in range(len(vertices[0]) - 1):  # Create side faces by connecting the base and top vertices
        faces.append([vertices[0][i], vertices[0][i + 1], vertices[1][i + 1], vertices[1][i]])
    faces.append([vertices[1][i] for i in range(len(vertices[1]))])  # Add the top face
    faces.append([vertices[0][i] for i in range(len(vertices[0]))])  # Add the bottom face
    
    ax.add_collection3d(Poly3DCollection(faces, color='cyan', linewidths=1, edgecolors='r', alpha=0.1))
    ax.text(np.mean(coords[:, 0]), np.mean(coords[:, 1]), height + 2, label, color='black', fontsize=10, ha='center')

# Read points from the specified CSV file
def read_points(filename):
    points = []
    with open(filename, 'r') as file:
        reader = csv.DictReader(file)  # Use DictReader to access specific columns by name
        for row in reader:
            try:
                altitude = float(row['altitude'])  # Extract altitude, longitude, and latitude as floats
                longitude = float(row['longitude'])
                latitude = float(row['latitude'])
                points.append((longitude, latitude, altitude))
            except ValueError:
                continue  # Skip invalid rows
    return points

# Plot the path in 3D and label points as A, B, C, ...
def plot_3d_path(filepath, ax):
    points = read_points(filepath)
    if not points:
        print("No valid points found in the file.")
        return
    x_coords, y_coords, z_coords = zip(*points)  # Separate longitude, latitude, and altitude
    ax.plot(x_coords, y_coords, z_coords, color='red', linewidth=2, marker='o', label="Path")  # Plot the path
    
    # Label points as A, B, C, ...
    for i, point in enumerate(points):
        ax.text(point[0], point[1], point[2], chr(65 + i), color='black', fontsize=10, ha='center', va='center')

# Plotting buildings and path in 3D
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# Variables to track the bounds for setting limits
min_x, max_x, min_y, max_y, min_height, max_height = float('inf'), -float('inf'), float('inf'), -float('inf'), 0, -float('inf')

# Loop through each building in the CSV data to plot the 3D cuboids
for idx, row in data.iterrows():
    longitude = row['longitude']
    latitude = row['latitude']
    breadth = row['breadth']
    length = row['length']
    height = row['altitude']  # Assume building height is equivalent to altitude
    label = str(idx + 1)  # Generate numeric building label
    plot_building_3d(longitude, latitude, breadth, length, height, ax, label)  # Plot the building
    min_x = min(min_x, longitude)
    max_x = max(max_x, longitude + length)
    min_y = min(min_y, latitude)
    max_y = max(max_y, latitude + breadth)
    max_height = max(max_height, height)

# File path to the points data for the 3D path
file_path = "/Users/falk0r/Desktop/3D_map/city_points_data.csv"

# Plot the 3D path
plot_3d_path(file_path, ax)

# Set plot limits based on the extents of the buildings and path
ax.set_xlim([min_x - 0.01, max_x + 0.01])
ax.set_ylim([min_y - 0.01, max_y + 0.01])
ax.set_zlim([0, max_height + 50])

# Label the axes
ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
ax.set_zlabel("Altitude (Height)")

# Adjust the aspect ratio for better visualization
ax.set_box_aspect([2, 2, 1])

# Set view angle for better city visualization
ax.view_init(elev=30, azim=30)

# Add legend for the path
ax.legend()

# Show the plot
plt.show()