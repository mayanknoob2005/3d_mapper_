import pandas as pd
import numpy as np
from shapely.geometry import Point, Polygon, LineString
from shapely.geometry import box

# Function to load points data from CSV
def load_points_data(file_path):
    return pd.read_csv(file_path)

# Function to load buildings data from CSV
def load_buildings_data(file_path):
    return pd.read_csv(file_path)

# Function to create a 3D LineString from points (longitude, latitude, altitude)
def create_path_from_points(points):
    path_points = []
    for _, row in points.iterrows():
        path_points.append((row['longitude'], row['latitude'], row['altitude']))
    return path_points  # List of tuples for 3D coordinates

# Function to check if a line intersects any building
def path_intersects_building(path, buildings):
    for _, building in buildings.iterrows():
        # Building as a cuboid (polygon in 2D with altitude as height)
        coords = eval(building['geometry'])  # Assuming building geometry is a list of coordinates
        building_polygon = Polygon([(coord[0], coord[1]) for coord in coords])
        building_bbox = building_polygon.bounds
        building_box = box(*building_bbox)  # Creating the bounding box for building
        for i in range(len(path) - 1):
            start = Point(path[i][0], path[i][1])
            end = Point(path[i + 1][0], path[i + 1][1])
            line = LineString([start, end])
            if line.intersects(building_box):
                return True, building_box  # Return the building box if intersected
    return False, None

# Function to adjust the path around the building
def adjust_path_around_building(path, building_box):
    adjusted_points = []
    for i in range(len(path) - 1):
        start = path[i]
        end = path[i + 1]
        
        # Check if the path intersects with the building's bounding box
        adjusted_start = list(start)
        adjusted_end = list(end)
        
        start_point = Point(start[0], start[1])
        end_point = Point(end[0], end[1])
        
        # Check if either point is near the building's box and adjust altitude
        if building_box.intersects(start_point.buffer(0.5)) or building_box.intersects(end_point.buffer(0.5)):
            # Adjust the path to go around the building by modifying altitude
            adjusted_start[2] += 50  # Increase altitude (or use a custom logic to avoid the building)
            adjusted_end[2] += 50
        
        adjusted_points.append(tuple(adjusted_start))
        adjusted_points.append(tuple(adjusted_end))
    return adjusted_points

# Function to save adjusted path to CSV
def save_adjusted_path(adjusted_points, output_file):
    adjusted_df = pd.DataFrame(adjusted_points, columns=["longitude", "latitude", "altitude"])
    adjusted_df['type'] = 'point'
    adjusted_df['name'] = [f"Point {i + 1}" for i in range(len(adjusted_points))]
    adjusted_df['geometry'] = adjusted_df.apply(lambda row: f"POINT ({row['longitude']} {row['latitude']} {row['altitude']})", axis=1)
    adjusted_df.to_csv(output_file, index=False)

# Main function to execute the pathfinding and adjustment
def main():
    points_data = load_points_data('/Users/falk0r/Desktop/3D_map/city_points_data.csv')
    buildings_data = load_buildings_data('/Users/falk0r/Desktop/3D_map/city_buildings_data.csv')

    # Create a path from point 1 to point 3 (index 0 to 2)
    path = create_path_from_points(points_data.loc[0:2])  # Points 1 to 3

    # Check if the path intersects any building
    intersects, building_box = path_intersects_building(path, buildings_data)
    
    if intersects:
        # Adjust the path around the building
        adjusted_points = adjust_path_around_building(path, building_box)
        
        # Save the adjusted path to CSV
        save_adjusted_path(adjusted_points, '/Users/falk0r/Desktop/3D_map/adjusted_city_path_data.csv')
        print("Adjusted path saved.")
    else:
        print("No intersection with buildings. Path is clear.")

if __name__ == "__main__":
    main()