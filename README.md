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
## Screenshots
 <img width="1599" height="790" alt="image" src="https://github.com/user-attachments/assets/af604b99-1f36-48cd-a5b9-a0912539599e" />
 <img width="1128" height="493" alt="image" src="https://github.com/user-attachments/assets/989fc50a-6c02-4eba-896d-f0778c1da2a7" />
 <img width="1596" height="935" alt="image" src="https://github.com/user-attachments/assets/adb0d083-5730-4f90-af66-0cc6f4218e5b" />
 <img width="1411" height="733" alt="image" src="https://github.com/user-attachments/assets/ba1a6fd9-344d-441f-9ae4-da106c1d186b" />
 <img width="1356" height="469" alt="image" src="https://github.com/user-attachments/assets/408dbfbc-0d05-4707-84f2-4f00604b3a54" />






## Conclusion
Demonstrates SDN-based centralized control and packet path tracing.
