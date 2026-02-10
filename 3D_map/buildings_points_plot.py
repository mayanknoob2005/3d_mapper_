import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from shapely.geometry import Polygon
from shapely import wkt
import geopandas as gpd
import string

# Function to extract the coordinates of the building base (polygon) and plot the 3D cuboid
def plot_building_3d(base_polygon, height, ax, label, position):
    coords = np.array(base_polygon.exterior.coords)

    vertices = [
        list(zip(coords[:, 0], coords[:, 1], np.zeros(len(coords)))),  # Base vertices at z=0
        list(zip(coords[:, 0], coords[:, 1], np.full(len(coords), height)))  # Top vertices at the given height
    ]
    
    faces = []

    # Create side faces by connecting the base and top vertices
    for i in range(len(vertices[0]) - 1):
        faces.append([vertices[0][i], vertices[0][i + 1], vertices[1][i + 1], vertices[1][i]])

    # Add the top face (connect the top vertices in a loop)
    top_face = [vertices[1][i] for i in range(len(vertices[1]))]
    faces.append(top_face)

    # Add the bottom face (connect the base vertices in a loop)
    bottom_face = [vertices[0][i] for i in range(len(vertices[0]))]
    faces.append(bottom_face)

    ax.add_collection3d(Poly3DCollection(faces, color='cyan', linewidths=1, edgecolors='r', alpha=0.2))

    ax.text(position[0], position[1], height + 2, f"{label}", color='black', fontsize=10, ha='center')

# Read the CSV file into a DataFrame for points
points_data = pd.read_csv("city_points_data.csv")

# Convert the geometry column back from WKT format to actual geometries (Points)
points_data['geometry'] = gpd.GeoSeries.from_wkt(points_data['geometry'])

# Convert the DataFrame to a GeoDataFrame for points
geo_points_data = gpd.GeoDataFrame(points_data, geometry='geometry')

# Set the CRS (Coordinate Reference System) to WGS84
geo_points_data.set_crs(epsg=4326, inplace=True)

# Extract longitude, latitude, and altitude for 3D plotting
longitudes = geo_points_data['longitude']
latitudes = geo_points_data['latitude']
altitudes = geo_points_data['altitude']

# Read the CSV file containing the building data
buildings_data = pd.read_csv("city_buildings_data.csv")

# Create the geometry column by creating a polygon from the building coordinates
buildings_data['geometry'] = buildings_data.apply(lambda row: Polygon([
    (row['longitude'], row['latitude']),
    (row['longitude'] + row['breadth'], row['latitude']),
    (row['longitude'] + row['breadth'], row['latitude'] + row['length']),
    (row['longitude'], row['latitude'] + row['length']),
]), axis=1)

# Check if the 'geometry' column exists in buildings_data and contains valid geometries
if 'geometry' not in buildings_data.columns:
    raise ValueError("The 'geometry' column is missing in the buildings data.")

# Create a 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Variables to track the bounds for setting limits
# Remove the unmatched closing parenthesis
min_x, max_x, min_y, max_y, min_height, max_height = float('inf'), -float('inf'), float('inf'), -float('inf'), float('inf'), -float('inf')
# Loop through each building in the CSV data to plot the 3D cuboids
for idx, row in buildings_data.iterrows():
    try:
        base = row['geometry']
        height = row['altitude']  # Adjust this if 'height' is stored in a different column
        
        coords = np.array(base.exterior.coords)
        centroid = np.mean(coords, axis=0)
        
        plot_building_3d(base, height, ax, idx + 1, centroid)

        # Update the bounds for the plot based on building coordinates and height
        min_x = min(min_x, coords[:, 0].min())
        max_x = max(max_x, coords[:, 0].max())
        min_y = min(min_y, coords[:, 1].min())
        max_y = max(max_y, coords[:, 1].max())
        min_height = min(min_height, 0)  # Minimum height is 0 (base level)
        max_height = max(max_height, height)
    except Exception as e:
        print(f"Error processing building {idx + 1}: {e}")

# Sort the points in alphabetical order based on their labels (or index)
sorted_points_data = geo_points_data.sort_values(by="geometry")

# Create a list of letters to use as labels (A, B, C, ...)
alphabet = list(string.ascii_uppercase)

# Plot the points in 3D as red dots and label them with letters
for idx, row in sorted_points_data.iterrows():
    label = alphabet[idx % len(alphabet)]  # Wrap around if there are more than 26 points
    ax.scatter(row['longitude'], row['latitude'], row['altitude'], color='red', s=30)
    ax.text(row['longitude'], row['latitude'], row['altitude'] + 2, label, color='black', fontsize=10, ha='center')

# Set plot limits based on the extents of the buildings
ax.set_xlim([min_x - 0.01, max_x + 0.01])  # Add a small padding to the x limits
ax.set_ylim([min_y - 0.01, max_y + 0.01])  # Add a small padding to the y limits
ax.set_zlim([min_height, max_height + 50])  # Add a small padding to the z limits (height)

# Label the axes
ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
ax.set_zlabel("Altitude (Height)")

# Adjust the aspect ratio for a more structured city view
ax.set_box_aspect([2, 2, 1])  # Aspect ratio for better visual proportion

# Set view angle for better city visualization (view from top-left)
ax.view_init(elev=30, azim=30)

# Show the plot
plt.show()