import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # Import Axes3D for 3D plotting
import string

# Read the CSV file into a DataFrame
data = pd.read_csv("city_points_data.csv")

# Convert the geometry column back from WKT format to actual geometries (Points)
data['geometry'] = gpd.GeoSeries.from_wkt(data['geometry'])  # Use GeoSeries directly here

# Convert the DataFrame to a GeoDataFrame
geo_data = gpd.GeoDataFrame(data, geometry='geometry')

# Set the CRS (Coordinate Reference System) to WGS84
geo_data.set_crs(epsg=4326, inplace=True)

# Extract longitude, latitude, and altitude for 3D plotting
longitudes = geo_data['longitude']
latitudes = geo_data['latitude']
altitudes = geo_data['altitude']

# Create a 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Create a list of letters to use as labels (A, B, C, ...)
alphabet = list(string.ascii_uppercase)

# Plot the points in 3D and label them with letters
for idx, row in geo_data.iterrows():
    label = alphabet[idx % len(alphabet)]  # Wrap around if there are more than 26 points
    ax.scatter(row['longitude'], row['latitude'], row['altitude'], color='red', s=50)  # Opaque red points
    ax.text(row['longitude'], row['latitude'], row['altitude'] + 2, label, color='black', fontsize=10, ha='center')

# Set plot limits based on the extents of the points
ax.set_xlim([longitudes.min() - 0.01, longitudes.max() + 0.01])  # Add a small padding to the x limits
ax.set_ylim([latitudes.min() - 0.01, latitudes.max() + 0.01])  # Add a small padding to the y limits
ax.set_zlim([altitudes.min() - 10, altitudes.max() + 10])  # Add a small padding to the z limits (height)

# Add title and labels
ax.set_title("City Points in 3D")
ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
ax.set_zlabel("Altitude")

# Adjust the view angle for better visualization
ax.view_init(elev=30, azim=30)

# Display the plot
plt.show()