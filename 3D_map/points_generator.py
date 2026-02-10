import geopandas as gpd
import pandas as pd
from shapely.geometry import Point

# Function to create a point with specific latitude, longitude, and altitude
def create_point_data(lon, lat, alt):
    # Create a point geometry using Shapely (longitude, latitude)
    point = Point(lon, lat)
    return point, alt, lon, lat

# Function to generate specific 3 points with latitude, longitude, and altitude
def generate_city_points():
    points = []
    
    # Define the specific points (longitude, latitude, altitude)
    specific_points = [
        {"name": "Point 1", "longitude": 200.1, "latitude": 70.1, "altitude": 200},
        {"name": "Point 2", "longitude": 450.2, "latitude": 100.2, "altitude": 100},
        {"name": "Point 3", "longitude": 610.3, "latitude": 200.3, "altitude": 50}
    ]
    
    for point_data in specific_points:
        # Create a point for each specific coordinate and altitude
        point, altitude, lon, lat = create_point_data(point_data["longitude"], point_data["latitude"], point_data["altitude"])
        
        # Store point data
        point_data = {
            "name": point_data["name"],
            "type": "point",
            "geometry": point,
            "altitude": altitude,
            "longitude": lon,
            "latitude": lat
        }
        points.append(point_data)
    
    return points

# Generate the specific 3 points
point_data = generate_city_points()

# Create a GeoDataFrame for the points
data = gpd.GeoDataFrame(point_data)

# Set the CRS (WGS84 with EPSG:4326)
data.set_crs(epsg=4326, inplace=True)

# Save the data to a CSV file for easy extraction of coordinates and altitude
# Extract geometry as a string representation for the CSV
data['geometry'] = data['geometry'].apply(lambda x: x.wkt)  # Convert geometry to WKT format
data[['name', 'type', 'geometry', 'altitude', 'longitude', 'latitude']].to_csv("city_points_data.csv", index=False)

# Save the data to a GeoJSON file for later use when plotting (this will store geometry in GeoJSON format)
data.to_file("city_points_data.geojson", driver="GeoJSON")

# Display the GeoDataFrame to verify the data
print(data)