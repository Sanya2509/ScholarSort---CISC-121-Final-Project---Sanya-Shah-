# ScholarSort---CISC-121-Final-Project---Sanya-Shah-

**ScholarSort - Scholarship Ranking System**
**CISC 121 Final Project | Queen's University**
**Author: Sanya Shah**




**1. Chosen Problem:**
ScholarSort is a scholarship applicant ranking system designed to organise applicants based on their academic performance, volunteer experience and essay scores. When evaluating multiple applicants, manually calculating scores and comparing results can be time-consuming. ScholarSort addresses this problem by calculating weighted scores and using the Merge Sort algorithm to rank applicants from highest to lowest score.


-Why I Chose This Problem?

Having personally applied for scholarships and received a scholarship from Queen’s University, I found this problem particularly interesting because I understand the importance of scholarship opportunities and the application process. I wanted to explore how technology could make the process of evaluating and ranking applicants more organised and efficient. This project allowed me to connect a real-life experience with my interest in computing by developing a system that considers multiple applicant criteria and automatically ranks candidates based on their weighted scores.

**2. Chosen Algorithm: Merge Sort**
Merge Sort was selected because it efficiently sorts applicant scores using a divide-and-conquer approach. The algorithm repeatedly divides the list of applicants into smaller sections, sorts those sections and merges them back together in descending order.

Why Merge Sort Fits the Problem:
-Merge Sort is suitable for ScholarSort because the application needs to rank scholarship applicants according to their calculated scores, from highest to lowest. Each applicant has a GPA, volunteer hours and essay score, which are combined into a weighted score out of 100.

-Merge Sort efficiently handles a list of applicants using the divide-and-conquer approach. Its time complexity is O(n log n), making it appropriate as the number of applicants increases. It also preserves the original relative order of applicants with equal scores because the merge step selects from the left sublist when scores are equal.

Time Complexity: O(n log n)
Auxiliary Space Complexity: O(n)


The application assumes that:

-Each applicant has a name, GPA, volunteer hours and essay score.

-GPA is measured on a 4.3 scale.

-Essay scores are measured out of 100.

-Higher weighted scores indicate stronger scholarship applications.

-Volunteer hours contribute up to the maximum allocated 20 points.






a.Preconditions and Input Validation:

The applicant list does not need to be sorted before Merge Sort runs. The algorithm accepts applicants in any order and produces a ranked list from highest to lowest.

Before an applicant is added, ScholarSort checks that:

-The applicant's name is not empty.

-GPA is provided and falls between 0 and 4.3.

-Volunteer hours are provided and are not negative.

-The essay score is provided and falls between 0 and 100.

If an entry is missing or outside the permitted range, the application displays a validation error instead of adding the applicant. Once the information is valid, the application calculates the weighted score and stores the applicant's record.







b. What the User Sees During the Merge Sort Simulation
The Merge Sort visualisation presents the algorithm's main stages using labelled groups of applicants:
-Original Applicant List: Displays the applicants before the recursive divisions begin.

-Recursive Divisions: Shows how the original list is repeatedly divided into smaller sublists.

-Single Element: Shows the base case, where each sublist contains one applicant and is therefore considered sorted.

-Merging Sorted Groups: Displays the groups being combined into sorted lists, with applicants arranged according to their scores.

-Final Sorted List: Displays all applicants in descending score order, from the highest score to the lowest.

The labels distinguish the original list, divided sublists, merge stages and final ranking. The visualisation updates when applicants are added or deleted, allowing users to see how the applicant list is reorganised.


**3. Python App Demo Video:**
[Watch the ScholarSort Demo](Demo%20Video.MP4)

Note: The demo video is relatively large (16.1 MB). If it does not open directly in your browser, please download the video to watch it.
Alternatively, you can watch the full ScholarSort demonstration on [Google Drive](https://drive.google.com/file/d/1Ssz_EInLTdEjGc8etkgRIJF3ksXyl130/view?usp=sharing).

Python App Screenshots:

1. ScholarSort Homepage
![Homepage](homepage.png)
2. Merge Sort Walkthrough
![Merge Sort Walkthrough](merge%20sort%20walkthrough.png)
3. Merge Sort Walkthrough – Part 2
![Merge Sort Walkthrough Part 2](merge%20sort%20walkthrough%20part%202.png)
4. Applicant Details and Scoring
![Applicant Details](applicant%20details.png)
5. Applicant Database\
![Applicant Database](applicant%20database.png)
6. Scholarship Ranking\
![Scholarship Ranking](scholarship%20ranking.png)
7. Merge Sort Visualization
![Merge Sort Visualization](merge%20sort%20visualization.png)
8. Merge Sort Visualization – Part 2
![Merge Sort Visualization Part 2](merge%20sort%20visualization%20part%202.png)
9. Interactive Merge Sort Challenge
![Online Game](online%20game.png)
10. Project Ending
![Project Ending](ending.png)



**4. Problem Breakdown & Computational Thinking**

Problem Breakdown:
The scholarship ranking problem can be divided into the following steps:
1.	Collect applicant information, including name, GPA, volunteer hours and essay score.
2.	Validate the applicant information.
3.	Calculate each applicant's weighted score.
4.	Store the applicant information and calculated score.
5.	Apply Merge Sort to organise applicants in descending order of their scores.
6.	Display the ranked applicants.
7.	Allow users to manage applicants and view the ranking results.
   
Four Pillars of Computational Thinking:
1. Decomposition

The scholarship-ranking problem is broken down into smaller, manageable steps. First, the user enters applicant information, including their name, GPA, volunteer hours and essay score. The application then validates the information, calculates each applicant's weighted score and stores the applicant's details. Once the applicants have been entered, Merge Sort divides the list into smaller sublists until each sublist contains one applicant. These sublists are then merged in descending order of their scores. Finally, the application displays the ranked applicants and allows the user to view the shortlist or manage applicant records.

2. Pattern Recognition

Merge Sort repeatedly follows the same divide-and-conquer pattern. It divides the applicant list into smaller halves until each sublist contains one applicant. During the merging process, it compares the applicants' calculated scores and places the applicant with the higher score first. This comparison and merging process is repeated at every level until all applicants are combined into one fully sorted list in descending order. The same comparison pattern is applied regardless of the number of applicants being ranked.

3. Abstraction

ScholarSort focuses on the information necessary for ranking applicants, particularly their names and calculated scores. Although GPA, volunteer hours and essay scores are entered separately, they are combined into one weighted score for the ranking process. The Merge Sort visualisation displays the original applicant list, the divisions into smaller sublists, the merging stages and the final sorted rankings. These are the most important steps for users to understand how the algorithm works. Internal implementation details, such as recursive function calls, index updates and temporary variables, are not displayed because they are not necessary for understanding the sorting process.

4. Algorithm Design

ScholarSort follows an input-processing-output structure through its Gradio graphical user interface (GUI).

Input: Users enter applicant details, including their name, GPA, volunteer hours and essay score, through the application interface.

Processing: The application validates the entered information, calculates the weighted score out of 100 and uses Merge Sort to arrange applicants in descending order.

Output: Users can view the applicant database, ranked results, scholarship shortlist and Merge Sort visualisation. They can also add or delete applicant records and interact with the application's learning features.


-Data Types and Structures
  
ScholarSort uses:
-Strings: Applicant names.
-Floating-point numbers: GPA, essay scores and calculated weighted scores.
-Integers: Volunteer hours.
-Lists: Collections of applicant records and the smaller sublists used by Merge Sort.
-Dictionaries: Individual applicant records containing their details and calculated scores.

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


Algorithm Flowchart:
The following flowchart illustrates the ScholarSort process.
```mermaid
flowchart TD
    A(["Start ScholarSort"]) --> B["Load starter applicant database"]
    B --> C["Display applicant details and initial rankings"]
    C --> D{"Select an action"}

    D -->|Add applicant| E["Enter name, GPA, volunteer hours and essay score"]
    E --> F{"Is input valid and name unique?"}
    F -->|No| G["Display error message"]
    G --> E
    F -->|Yes| H["Calculate weighted score"]
    H --> I["Add applicant to database"]
    I --> J["Update rankings and visualization"]

    D -->|Delete applicant| K["Select applicant from dropdown"]
    K --> L{"Is an applicant selected?"}
    L -->|No| M["Display selection error"]
    M --> C
    L -->|Yes| N["Remove applicant from database"]
    N --> J

    D -->|Run Merge Sort| O["Apply Merge Sort to applicant records"]
    O --> P["Divide list into smaller sublists"]
    P --> Q["Continue until single-element lists"]
    Q --> R["Compare scores and merge in descending order"]
    R --> S["Display ranked applicants and visualization"]
    S --> T["Select shortlist size (1–10)"]
    T --> U["Display shortlisted applicants"]
    U --> D

    D -->|Take quiz| V["Answer and submit quiz questions"]
    V --> W["Display answer feedback"]
    W --> X{"Are more questions remaining?"}
    X -->|Yes| V
    X -->|No| Y["Display final quiz score"]
    Y --> D

    D -->|Finish| Z(["End"])
```


**5. Steps to Run the Application**
Requirements:
•	Python 3
•	Gradio
•	Plotly

Installation:

-Download this GitHub repository.

-Open a terminal in the project folder.

-Install the required dependencies: 

pip install -r requirements.txt

-Run the application:

python app.py

-Open the local URL displayed in the terminal to access ScholarSort.

   
**6. Render Deployment**
   
**Live Application:** [ScholarSort – Scholarship Ranking System](https://scholarsort-cisc-121-final-project-sanya.onrender.com/)

ScholarSort is deployed on Render and can be accessed through the link above.


**7. Testing & Verification**
The application was tested using different applicant inputs to verify score calculations, ranking accuracy, input validation, and application functionality.

Test 1: Multiple Applicants – Score Calculation and Ranking - Objective: Verify that the application correctly calculates weighted scores and ranks applicants from highest to lowest.

Test Inputs:

| Applicant | GPA | Volunteer Hours | Essay Score |
|---|---:|---:|---:|
| Chris | 4.3 | 60 | 95 |
| Alex | 4.0 | 80 | 90 |
| Bella | 3.5 | 100 | 85 |
| Diana | 3.8 | 90 | 80 |
| Ethan | 3.2 | 70 | 75 |

Expected Result: All five applicants should be added successfully, their weighted scores should be calculated correctly, and they should appear in descending order of final score.

Actual Result: All five applicants were added successfully. The calculated scores matched the expected values, and the Scholarship Ranking section displayed them in the correct descending order.

Status: PASS

Evidence:
![Test 1 Part 1](test%201%20part%201.png)
![Test 1 Part 2](test%201%20part%202.png)



Test 2: Invalid Input Handling
Objective: Verify that the application rejects invalid GPA values.

Test Input: GPA of 4.9 (above the permitted maximum of 4.3).

Expected Result: The application should reject the applicant and display a validation error.

Actual Result: The application displayed "Error: GPA must be between 0 and 4.3." and rejected the invalid entry.

Status: PASS

Evidence:
![Test 2 - Invalid Input](test%202%20invalid%20input.png)


Test 3: Shortlist Slider – Boundary Validation
Objective: Verify that the shortlist slider prevents users from selecting a value above its maximum limit.
Test Input: Shortlist size of 11 (maximum allowed: 10).

Expected Result: The application should reject the value and display an error.

Actual Result: The application displayed "Value 11 is greater than maximum value 10."

Status: PASS

Evidence:

![Test 3 - Slider Boundary Validation](test%203%20slider%20boundary.png)



Test 4: Quiz Navigation and Answer Validation
Objective: Verify that the quiz prevents users from proceeding without selecting and submitting an answer.

Test Input: Attempt to continue to the next question without selecting an answer.

Expected Result: The application should prevent progression and display a validation message asking the user to select an answer before submitting.

Actual Result: The application displayed "Select an answer before submitting." when no answer was selected.

Status: PASS

Evidence:

![Test 4 - Quiz Validation](test%204%20quiz%20validation.png)



**8. Author & AI Acknowledgment**
    
Author: Sanya Shah
Course: CISC 121 - Queen's University

I developed ScholarSort as my CISC 121 final project, implementing the Merge Sort algorithm in Python and building an interactive interface using Gradio.

AI Acknowledgment: ChatGPT was used as an assistance tool during development for understanding programming concepts, troubleshooting code, refining explanations and improving project documentation. The Merge Sort implementation and application were developed and reviewed as part of this project.

AI Conversation Link: [View the AI Conversation Link](https://chatgpt.com/share/6b1a6268-3704-83e9-8555-edda601baa47)

Github Repository Link: [View the ScholarSort GitHub Repository](https://github.com/Sanya2509/ScholarSort---CISC-121-Final-Project---Sanya-Shah-)
