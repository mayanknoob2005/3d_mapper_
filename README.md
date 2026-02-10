🛰️ 3D Urban Navigation & Path Plotter

A 3D visualization system that plots buildings in a city environment and computes the optimal path between two points, simulating a flying car or drone navigation system.

The project combines 3D plotting, spatial geometry, and path computation to create an interactive navigation experience in an urban space.

🚀 Features • 3D visualization of buildings (height-based blocks) • Interactive source and destination points • Euclidean / shortest path computation • Animated path traversal (like flying car navigation) • Bird-eye and free-rotation camera views • Real-time distance calculation

⸻

🧠 Concept

The system models a city as a 3D space: • Buildings are represented as vertical cuboids. • Points are placed in 3D coordinates. • A path is computed between two points. • The path is visualized as a trajectory in space.

This mimics how: • Drones • Flying taxis • Game navigation systems plan movement in 3D environments.

⸻

🛠️ Tech Stack

(Adjust this based on what you used) • Python • NumPy • Matplotlib / Plotly (for 3D plotting) • Custom geometry & path logic

⸻

📦 Installation

pip3 install numpy matplotlib plotly

⸻

▶️ How It Works 1. Define building coordinates and heights. 2. Plot them as 3D blocks. 3. Select two points in space. 4. Compute distance / path. 5. Render animated navigation.

⸻

📊 Example Output • 3D city view • Start point (green) • End point (red) • Path line (blue) • Distance displayed in real-time

⸻

🔍 Use Cases • Drone navigation simulation • Flying car routing • Game AI path planning • Smart city visualization • Robotics spatial planning

⸻

🧩 Future Improvements • Obstacle avoidance (A* in 3D) • Real map data (OpenStreetMap) • Collision detection • Multiple vehicles • Real-time user input

⸻

🧑‍💻 Author

Mayank First-year student, IIT Interested in AI/ML, visualization, and real-world simulations.

⸻

💡 Inspiration

Inspired by: • Google Maps 3D • Flying car concepts • Drone navigation systems • Game engines (Unity / Unreal)

⸻

One-liner for GitHub

A 3D city navigation system that visualizes buildings and simulates optimal flying paths between two points.

⸻

