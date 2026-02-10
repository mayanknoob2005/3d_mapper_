import geopandas as gpd
import pandas as pd
import random
from shapely.geometry import Polygon

# Function to create a 3D cuboid representation for a building
def create_building_data(center_x, center_y, length, breadth, height):
    half_length = length / 2
    half_breadth = breadth / 2

    # Calculate the 4 corner points of the base
    bottom_left = (center_x - half_breadth, center_y - half_length)
    bottom_right = (center_x + half_breadth, center_y - half_length)
    top_left = (center_x - half_breadth, center_y + half_length)
    top_right = (center_x + half_breadth, center_y + half_length)

    # Base polygon (only for 2D representation)
    base_polygon = Polygon([
        (bottom_left[0], bottom_left[1]),
        (bottom_right[0], bottom_right[1]),
        (top_right[0], top_right[1]),
        (top_left[0], top_left[1]),
        (bottom_left[0], bottom_left[1])
    ])

    # Height as a separate field, to be stored as an attribute
    return base_polygon, height

# Function to generate buildings in a grid-like city layout
def generate_city_layout(n, min_x, max_x, min_y, max_y, min_length, max_length, min_breadth, max_breadth, min_height, max_height, rows, cols, extra_space=0.3):
    buildings = []
    building_polygons = []  # To track the existing polygons and avoid overlap
    spacing_x = (max_x - min_x) / (cols + 1 + extra_space)  # Space between buildings in x-direction
    spacing_y = (max_y - min_y) / (rows + 1 + extra_space)  # Space between buildings in y-direction

    building_idx = 1  # Start numbering buildings from 1
    for row in range(rows):
        for col in range(cols):
            # Calculate the center of the building
            center_x = min_x + (col + 1) * spacing_x
            center_y = min_y + (row + 1) * spacing_y

            # Randomize the dimensions using the range from the two buildings
            length = random.uniform(min_length, max_length)  # Random length between the two buildings
            breadth = random.uniform(min_breadth, max_breadth)  # Random breadth between the two buildings
            height = random.randint(min_height, max_height)  # Random height between the two buildings

            # Create building base polygon
            base_polygon, building_height = create_building_data(center_x, center_y, length, breadth, height)

            # Check if the new building intersects with any existing building
            overlap_found = False
            for existing_polygon in building_polygons:
                if base_polygon.intersects(existing_polygon):  # If there's an overlap
                    overlap_found = True
                    break

            if not overlap_found:  # If no overlap is found, add the building
                building_polygons.append(base_polygon)  # Add this polygon to the list
                building_data = {
                    "name": str(building_idx),  # Store numeric value as name (e.g., '1', '2', ...)
                    "type": "building",
                    "longitude": center_x,
                    "latitude": center_y,
                    "altitude": building_height,
                    "breadth": breadth,
                    "length": length
                }
                buildings.append(building_data)
                building_idx += 1

                if building_idx > n:  # Stop if we have reached the required number of buildings
                    break
        if building_idx > n:  # Stop if we have reached the required number of buildings
            break

    return buildings

# Define the area within which buildings will be generated (Latitude and Longitude bounds)
min_x, max_x = 77.0, 880.0  # Longitude bounds
min_y, max_y = 12.0, 210.0  # Latitude bounds

# Dimensions of the two buildings (building_a and building_b)
building_a_length = 35.050
building_a_breadth = 35.001
building_a_height = 300

building_b_length = 15.0015
building_b_breadth = 15.0015
building_b_height = 100

# Use the dimensions of building_a and building_b to set min/max ranges
min_length = min(building_a_length, building_b_length)
max_length = max(building_a_length, building_b_length)

min_breadth = min(building_a_breadth, building_b_breadth)
max_breadth = max(building_a_breadth, building_b_breadth)

min_height = min(building_a_height, building_b_height)
max_height = max(building_a_height, building_b_height)

# Specify the number of rows and columns in the grid
rows, cols = 5, 10  # 5 rows and 10 columns to create 50 buildings

# Generate 50 buildings in a grid layout
building_data = generate_city_layout(50, min_x, max_x, min_y, max_y, min_length, max_length, min_breadth, max_breadth, min_height, max_height, rows, cols)

# Create a DataFrame for the buildings
data = pd.DataFrame(building_data)

# Save the data to a CSV file for easy extraction of coordinates and attributes
data.to_csv("city_buildings_data.csv", index=False)

# Display the DataFrame to verify the data
print(data)