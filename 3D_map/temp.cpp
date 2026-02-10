#include <iostream>
#include <fstream>
#include <sstream>
#include <vector>
#include <string>

using namespace std;

struct Point {
    double longitude, latitude, altitude;
    string name;
};

bool isIntersecting(const Point &p1, const Point &p2, const vector<Point> &buildings) {
    // Dummy check for intersection (replace with real logic)
    // Just checks if any point in buildings lies between p1 and p2
    for (const auto &building : buildings) {
        if (building.longitude > p1.longitude && building.longitude < p2.longitude &&
            building.latitude > p1.latitude && building.latitude < p2.latitude) {
            return true;
        }
    }
    return false;
}

void findPath(const Point &start, const Point &end, const vector<Point> &buildings, vector<Point> &path) {
    // Start with a basic direct path from start to end
    path.push_back(start);

    // Add intermediate points to avoid buildings (dummy approach, should be replaced with real pathfinding)
    if (isIntersecting(start, end, buildings)) {
        // Adding some intermediate points (adjusted slightly)
        path.push_back({start.longitude + 0.1, start.latitude + 0.1, start.altitude}); // Point 2
        path.push_back({end.longitude - 0.1, end.latitude - 0.1, end.altitude}); // Point 3
    }

    path.push_back(end);
}

void writeCSV(const string &filename, const vector<Point> &path) {
    ofstream file(filename);
    if (file.is_open()) {
        file << "name,type,geometry,altitude,longitude,latitude\n";
        int pointNum = 1;
        for (const auto &point : path) {
            file << "Point " << pointNum++ << ",point,POINT (" << point.longitude << " " << point.latitude << "),"
                 << point.altitude << "," << point.longitude << "," << point.latitude << "\n";
        }
        file.close();
    }
}

vector<Point> readCSV(const string &filename) {
    vector<Point> points;
    ifstream file(filename);
    string line;
    while (getline(file, line)) {
        stringstream ss(line);
        string name;
        double longitude, latitude, altitude;
        if (line.find("longitude") != string::npos) continue; // skip header
        getline(ss, name, ',');
        ss >> longitude;
        ss.ignore();
        ss >> latitude;
        ss.ignore();
        ss >> altitude;
        points.push_back({longitude, latitude, altitude, name});
    }
    return points;
}

int main() {
    // Read points and buildings data
    vector<Point> points = readCSV("/Users/falk0r/Desktop/3D_map/city_points_data.csv");
    vector<Point> buildings = readCSV("/Users/falk0r/Desktop/3D_map/city_buildings_data.csv");

    // Assuming the start point is A and end point is C (replace as necessary)
    Point A = points[0]; // start point
    Point C = points[2]; // end point (change this as needed)

    // Find the path
    vector<Point> path;
    findPath(A, C, buildings, path);

    // Write the path to a CSV file
    writeCSV("/Users/falk0r/Desktop/3D_map/city_path_data.csv", path);

    return 0;
}