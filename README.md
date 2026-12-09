# MET-CS526

PROBLEM 1:

Alrogithm: For this problem, I used a dynamic programming with a bottom-up approach. The mountain is represented as a directed acyclic graph (DAG), each cell represents a vertex, and a directed edge exists from a cell to any of its eight neighboring cells with a strictly lower altitude. Since the altitude must decrease with every movement, cycles cannot occur. Instead of building a separate graph, I used the row and column positions to access the neighbors of each cell. I created a list containing the altitude, row, and column of every cell, and sorted it from lowest to highest altitude. This creates a reverse topological ordering of the graph. The main idea behind my algorithm is that the longest path starting from its lower neighbors. By processing the lowest cells first, these smaller subproblems are already solved when I reach a higher cell. I used a 2D dynamic programming table initialized to zero. For each cell, I checked all 8 neighbors and took the maximum stored path length among its strictly lower neighbors, adding one for the movement. If there are no lower neighbors, the path length stays zero. Storing these results allows me to reuse previously calculated path length instead of repeatedly exploring the same paths. Cells with equal altitudes cannot be traveled between. I also kept track of the maximum path length across the entire mountain because the longest ski run does not necessarily start at the highest point. The final result represents the number of movements rather than the number of cells visited. The overall time complexity of my algorithm is O(N log N), where N is the total number of cells. This is mainly due to sorting the cells, since checking the 8 neighbors of each cell only takes O(N) time overall. The space complexity is O(N) because of the mountain, cell list, and dynamic programming table all depend on the total number of cells. 

How to run: I ran the commands below in the terminal from my Final Exam folder. All the results matched the expected outputs in the exam. 

Commands:

Get-Content "Final Exam Input Files\ski_input1.txt" | python problem1.py

Get-Content "Final Exam Input Files\ski_input2.txt" | python problem1.py

Get-Content "Final Exam Input Files\ski_input3.txt" | python problem1.py

Get-Content "Final Exam Input Files\ski_input4.txt" | python problem1.py

Get-Content "Final Exam Input Files\ski_input5.txt" | python problem1.py

Get-Content "Final Exam Input Files\ski_input6.txt" | python problem1.py

Get-Content "Final Exam Input Files\ski_input7.txt" | python problem1.py

Get-Content "Final Exam Input Files\ski_input8.txt" | python problem1.py


PROBLEM 2:

Algorithm: For this problem, I used a greedy algorithm with a priority queue implemented using a heap. The main idea behind my algorithm is to always repair the largest existing crack at each time unit to minimize the amount of water entering the village. Repairing the largest crack removes the biggest possible source of incoming water at that time. Since all remaining cracks grow at the same rate, a larger crack will stay larger than a smaller crack until one of them is repaired. Fixing a smaller crack first would allow more water to enter the village. Therefore, repairing the largest crack first minimizes the amount of incoming water. At each time unit, I added all newly appearing cracks to the heap, removed the largest existing crack, and updated the water level by adding the combined size of the remaining cracks and subtracting the drainage amount. I kept track of the maximum water level throughout the simulation. If the water level reached or exceeded the threshold, the program stopped and printed FLOOD, then the time and water level. Otherwise, when all the cracks were repaired, the program printed SAFE and the maximum water level reached.

Optimization:

To make the program more efficient, I avoided updating the size of every crack individually at each time unit. Instead, I stored the initial size minus the arrival time in the heap. This allowed me to calculate the current size of a crack by adding the current time. I used negative values in the heap because Python's heapq is a min-heap, and I needed to remove the largest crack first. I also kept a running total of the sizes of the remaining cracks. Since every crack grows by one at the end of each time unit, I added the number of remaining cracks to the total instead of going through each crack individually. Another way I improved the running time was by skipping time units when there were no cracks to repair. I calculated how much water drained during that gap and jumped directly to the next arrival time. This was especially useful for flood_11.txt, where the time values were very large. I also used buffered input reading to help with the larger input files. The overall time complexity of my algorithm is O(n log n), where n is the total number of cracks. This is mainly due to adding and removing cracks from the heap. The space complexity is O(n) because both the input list and the heap depend on the number of cracks. 

How to run: I ran the commands below in the terminal from my Final Exam folder. All the results matched the expected outputs in the exam. In the commands, I used the -Raw option in PowerShell for this problem to read the entire input file at once rather than line by line, which helped reduce the running time for the larger files. 

Commands: 

Get-Content -Raw "Final Exam Input Files\flood_1.txt" | python problem2.py

Get-Content -Raw "Final Exam Input Files\flood_2.txt" | python problem2.py

Get-Content -Raw "Final Exam Input Files\flood_3.txt" | python problem2.py

Get-Content -Raw "Final Exam Input Files\flood_4.txt" | python problem2.py

Get-Content -Raw "Final Exam Input Files\flood_5.txt" | python problem2.py

Get-Content -Raw "Final Exam Input Files\flood_6.txt" | python problem2.py

Get-Content -Raw "Final Exam Input Files\flood_7.txt" | python problem2.py

Get-Content -Raw "Final Exam Input Files\flood_8.txt" | python problem2.py

Get-Content -Raw "Final Exam Input Files\flood_9.txt" | python problem2.py

Get-Content -Raw "Final Exam Input Files\flood_10.txt" | python problem2.py

Get-Content -Raw "Final Exam Input Files\flood_11.txt" | python problem2.py

Get-Content -Raw "Final Exam Input Files\flood_12.txt" | python problem2.py


PROBLEM 3:

Algorithm: For this problem, I used Kruskal's algorithm to find the minimum spanning tree of the park. I represented each site as a vertex and each trail as an undirected edge, where the weight of the edge represents the cost of paving the trail. The main idea behind my algorithm is to select the cheapest available trail that connects two previous disconnected groups of sites. I first sorted the trails by cost in ascending order. Since Python's sort is stable, trails with the same cost are considered in the order they appear in the input file. I then went through the sorted trails and used my union find structure to determine whether adding each trail would create a cycle. If it did not create a cycle, I added the trail to the list of selected trails and updated the total cost. The algorithm stops when n-1 trails have been selected, where n is the total number of sites. If fewer than n-1 trails are selected after going through all the available trails, the park cannot be fully connected. 

Union find structure: I implemented my own union-find structure using two dictionaries to store the parent of each site and the size of each group. Initially, every site is its own parent and belongs to a group of size one. The find() method finds the root of the group that a site belongs to. I used path compression to update the parent of each visited site directly to its root, making future searches more efficient. The union() method compared the roots of the two sites. If both sites have the same root, they are already connected, meaning that adding the trail would create a cycle. But, in this case, the trail is rejected. If the roots are different, the two groups are combined. I used union by size, which attaches the smaller group to the larger group to prevent the structure from becoming really deep. This also handles trails that connects a site to itself and repeated trails between sites. 

How to run: I ran the commands below in the terminal from my Final Exam folder. All the results matched the expected outputs in the exam.

Commands:

Get-Content "Final Exam Input Files\park_input1.txt" | python problem3.py

Get-Content "Final Exam Input Files\park_input2.txt" | python problem3.py

Get-Content "Final Exam Input Files\park_input3.txt" | python problem3.py

Get-Content "Final Exam Input Files\park_input4.txt" | python problem3.py

Get-Content "Final Exam Input Files\park_input5.txt" | python problem3.py

Get-Content "Final Exam Input Files\park_input6.txt" | python problem3.py

Get-Content "Final Exam Input Files\park_input7.txt" | python problem3.py

Get-Content "Final Exam Input Files\park_input8.txt" | python problem3.py




















