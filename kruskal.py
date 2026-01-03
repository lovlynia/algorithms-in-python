
#Kruskal's Algorithm Python Implementation 
#To find Min of Spanning Tree 

#Stephanie Abundio 
#Date: 12/13/2025 

edges = [
    (4,0,1),#first column is weight, second vertex 1, third vertex 2
    (6,0,2),
    (6,1,2),
    (3,1,3),
    (2,2,3)
]

num_vertices=4 #number of vertices

edges.sort() #sort edges by weight

selected_edges = [] #list to store selected edges
selected_vertices = set() #set to store selected vertices

print("Edge : Weight")#output column header

for weight, u,v in edges: 
    if u not in selected_vertices or v not in selected_vertices: 
        selected_edges.append((u,v,weight))
        selected_vertices.add(u)
        selected_vertices.add(v)
        print(u,"-",v,":",weight)

        if len(selected_edges) == num_vertices - 1:
            break #exit loop  

