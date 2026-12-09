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


