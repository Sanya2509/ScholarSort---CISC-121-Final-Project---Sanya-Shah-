# ScholarSort---CISC-121-Final-Project---Sanya-Shah-

ScholarSort - Scholarship Ranking System
CISC 121 Final Project | Queen's University
Author: Sanya Shah

1. Chosen Problem:
ScholarSort is a scholarship applicant ranking system designed to organise applicants based on their academic performance, volunteer experience and essay scores. When evaluating multiple applicants, manually calculating scores and comparing results can be time-consuming. ScholarSort addresses this problem by calculating weighted scores and using the Merge Sort algorithm to rank applicants from highest to lowest score.


2. Chosen Algorithm: Merge Sort
Merge Sort was selected because it efficiently sorts applicant scores using a divide-and-conquer approach. The algorithm repeatedly divides the list of applicants into smaller sections, sorts those sections and merges them back together in descending order.

Why Merge Sort?
•	Efficient for sorting larger lists of applicants.
•	Has a consistent time complexity of O(nlogn).
•	Maintains the relative order of applicants with equal scores through stable merging.

Time Complexity: O(n log n)
Auxiliary Space Complexity: O(n)


3. Demo – Screenshots / Video

4. Problem Breakdown & Computational Thinking
   
Problem Breakdown:
The scholarship ranking problem can be divided into the following steps:
1.	Collect applicant information, including name, GPA, volunteer hours and essay score.
2.	Validate the applicant information.
3.	Calculate each applicant's weighted score.
4.	Store the applicant information and calculated score.
5.	Apply Merge Sort to organise applicants in descending order of their scores.
6.	Display the ranked applicants.
7.	Allow users to manage applicants and view the ranking results.
   
4 Pillars of Computational Thinking
1. Decomposition
The problem was divided into smaller tasks: collecting applicant information, validating inputs, calculating weighted scores, sorting applicants and displaying the results. Each task contributes to the overall ranking system.
2. Pattern Recognition
Every applicant follows the same scoring process and is evaluated using the same three criteria. The repeated pattern allows the scoring calculation to be performed consistently for every applicant. Similarly, Merge Sort repeatedly divides lists and merges sorted sections.
3. Abstraction
The system focuses on the information needed to rank applicants: GPA, volunteer hours and essay scores. Other information that does not affect the ranking is excluded from the calculation. The interface presents the final scores and rankings without requiring users to understand every internal step of the algorithm.
4. Algorithm Design
The application follows an input-processing-output structure:
•	Input: Applicant names, GPA, volunteer hours and essay scores.
•	Processing: Validate inputs, calculate weighted scores and apply Merge Sort.
•	Output: Display applicants in descending order of their final scores.

Scoring Formula
Each applicant receives a score out of 100 using the following weighted calculation:
•	GPA: 40%
•	Volunteer hours: 20%
•	Essay score: 40%
The scoring formula is:
gpa_score = (gpa/4.3)*40
volunteer_score = (min(hours, 100) / 100)*20
essay_score = (essay/100)*40
final_score = gpa_score+ volunteer_score + essay_score


Algorithm Flowchart


6. Steps to Run the Application
Requirements:
•	Python 3
•	Gradio
•	Plotly

Installation:
1.	Download this GitHub repository.
2.	Open a terminal in the project folder.
3.	Install the required dependencies: 
pip install -r requirements.txt
4.	Run the application:
python app.py
5.	Open the local URL displayed in the terminal to access ScholarSort.
6. Render Deployment
   
**Live Application:** [ScholarSort – Scholarship Ranking System](https://scholarsort-cisc-121-final-project-sanya.onrender.com/)
ScholarSort is deployed on Render and can be accessed through the link above.

8. Testing & Verification

9. Author & AI Acknowledgment
    
Author: Sanya Shah
Course: CISC 121 – Queen's University
I developed ScholarSort as my CISC 121 final project, implementing the Merge Sort algorithm in Python and building an interactive interface using Gradio.
AI Acknowledgment: ChatGPT was used as an assistance tool during development for understanding programming concepts, troubleshooting code, refining explanations and improving project documentation. The Merge Sort implementation and application were developed and reviewed as part of this project.

AI Conversation Link:
GitHub Repository: 

