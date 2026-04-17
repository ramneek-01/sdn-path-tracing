# SDN Path Tracing Tool (POX + Mininet)

## Objective
To identify and display the path taken by packets using Software Defined Networking (SDN).

## Technologies Used
- Mininet
- POX Controller
- OpenFlow
- Python

## Topology
Linear topology with 3 switches:

h1 → s1 → s2 → s3 → h2

## How It Works
- POX controller handles PacketIn events
- Learns MAC addresses dynamically
- Applies forwarding decisions (flooding or learned port)
- Logs packet traversal

## Path Output
The path between hosts is displayed using:

h1 → s1 → s2 → s3 → h2

## How to Run

### Step 1: Run Controller
cd pox  
python3 pox.py openflow.of_01 my_controller  

### Step 2: Run Mininet
sudo mn --topo linear,3 --controller=remote  

### Step 3: Test
pingall  
h1 ping h2  

### Step 4: Run Path Tool
python3 path_trace.py  

## Output
- PacketIn logs in controller
- Successful ping
- Path display

## Conclusion
Demonstrates SDN-based centralized control and packet path tracing.
