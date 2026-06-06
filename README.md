# Intelligent Route Planner Using Graph Algorithms

## Project Overview

The Intelligent Route Planner is a Data Structures and Algorithms (DSA) based project that simulates how modern navigation and logistics systems determine the most efficient route between locations.

The project models a city transportation network as a weighted graph, where:

* Locations are represented as Nodes (Vertices)
* Roads are represented as Edges
* Distance and Travel Time are represented as Edge Weights

Using Graph Algorithms such as Dijkstra's Algorithm, Breadth-First Search (BFS), and Depth-First Search (DFS), the system calculates optimized routes and provides network traversal insights.

This project demonstrates practical applications of graph theory in real-world navigation systems such as Google Maps, Uber, Ola, Swiggy, Zomato, and logistics platforms.

---

## Problem Statement

Finding the shortest and most efficient route between two locations is a common challenge in transportation, logistics, and delivery systems.

Traditional navigation systems must consider:

* Multiple locations
* Various connecting roads
* Different travel distances
* Estimated travel times
* Network connectivity

This project solves the route optimization problem by applying graph algorithms to identify optimal paths efficiently.

---

## Real-World Applications

### Navigation Systems

* Google Maps
* Apple Maps
* Waze

### Ride Sharing Platforms

* Uber
* Ola
* Lyft

### Delivery Platforms

* Swiggy
* Zomato
* Blinkit
* Instamart

### Logistics & Transportation

* Amazon Logistics
* DHL
* FedEx
* Supply Chain Networks

### Smart City Infrastructure

* Traffic Management Systems
* Emergency Response Routing
* Public Transportation Optimization

---

## DSA Concepts Implemented

### Graph Data Structure

* Weighted Graph
* Adjacency List Representation

### Graph Traversal Algorithms

* Breadth First Search (BFS)
* Depth First Search (DFS)

### Shortest Path Algorithm

* Dijkstra's Algorithm

### Additional Concepts

* Priority Queue
* Min Heap
* Path Reconstruction
* Route Cost Calculation
* Network Connectivity Analysis

---

## System Workflow

```text
Locations
    │
    ▼
Graph Creation
    │
    ▼
Nodes and Edges
    │
    ▼
Distance / Time Weights
    │
    ▼
Dijkstra Algorithm
    │
    ▼
Shortest Path Calculation
    │
    ▼
Route Reconstruction
    │
    ▼
Optimized Route Output
```

---

## Project Features

### Route Optimization

* Shortest path calculation
* Distance-based optimization
* Time-based optimization

### Graph Traversal

* BFS traversal analysis
* DFS traversal analysis

### Network Analytics

* Route cost computation
* Travel time estimation
* Connectivity analysis

### Interactive Dashboard

* Streamlit-based UI
* Professional route analytics dashboard
* Interactive controls
* Graph visualization

### Visualization

* Route highlighting
* Graph rendering
* Node and edge inspection

---

## Project Architecture

```text
User Input
│
├── Source Location
├── Destination Location
└── Optimization Metric
        │
        ▼
Graph Engine
│
├── Graph Construction
├── Adjacency List
├── Edge Weight Storage
└── Node Management
        │
        ▼
Algorithm Layer
│
├── BFS
├── DFS
└── Dijkstra
        │
        ▼
Route Processing
│
├── Path Reconstruction
├── Distance Calculation
├── Time Calculation
└── Route Summary
        │
        ▼
Visualization Layer
│
├── Dashboard
├── Graph Rendering
└── Analytics Output
```

---

## Project Structure

```text
Intelligent-Route-Planner-Graph-Algorithms/
│
├── src/
│   ├── graph.py
│   ├── algorithms.py
│
├── images/
│
├── outputs/
│
├── docs/
│
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

### Folder Description

| Folder           | Purpose                                 |
| ---------------- | --------------------------------------- |
| src              | Core graph and algorithm implementation |
| images           | Project screenshots                     |
| outputs          | Generated route reports                 |
| docs             | Documentation files                     |
| app.py           | Main Streamlit dashboard                |
| README.md        | Project documentation                   |
| requirements.txt | Python dependencies                     |

---

## Technologies Used

### Programming Language

* Python

### Libraries

* Streamlit
* Graphviz
* Heapq
* Collections

### Algorithms

* Dijkstra's Algorithm
* Breadth First Search
* Depth First Search

### Data Structures

* Graph
* Adjacency List
* Queue
* Stack
* Priority Queue
* Min Heap

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/Intelligent-Route-Planner-Graph-Algorithms.git
```

### Navigate to Project

```bash
cd Intelligent-Route-Planner-Graph-Algorithms
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Requirements File

```text
streamlit
graphviz
```

---

## Run the Project

### Start Streamlit Application

```bash
streamlit run app.py
```

After execution:

```text
Local URL:
http://localhost:8501
```

Open the URL in your browser.

---

## Sample Network

```text
H1 ---- S1 ---- A1
|       |
|       |
S4 ---- S3 ---- H2
|
|
S2
```

Each connection contains:

* Distance (KM)
* Speed Limit (KM/H)
* Travel Time (Minutes)

---

## Sample Output

### Route Query

```text
Source      : H1
Destination : H2
Metric      : Distance
```

### Optimized Route

```text
H1 → S4 → S3 → H2
```

### Total Distance

```text
20.7 KM
```

### Total Travel Time

```text
29.75 Minutes
```

---

## Algorithms Explained

### Breadth First Search (BFS)

BFS explores nodes level by level.

Uses:

* Connectivity checking
* Network exploration
* Reachability analysis

Time Complexity:

```text
O(V + E)
```

---

### Depth First Search (DFS)

DFS explores one branch completely before backtracking.

Uses:

* Structural analysis
* Graph exploration
* Dependency traversal

Time Complexity:

```text
O(V + E)
```

---

### Dijkstra's Algorithm

Calculates the shortest path between source and destination using a priority queue (min heap).

Uses:

* Route optimization
* Navigation systems
* Logistics planning

Time Complexity:

```text
O((V + E) log V)
```

---


## Learning Outcomes

After completing this project, I learned:

* Graph Data Structures
* Adjacency List Representation
* BFS Traversal
* DFS Traversal
* Dijkstra's Algorithm
* Priority Queues
* Min Heap Optimization
* Route Reconstruction
* Network Analysis
* Software Project Documentation
* GitHub Project Management


---




---



---


