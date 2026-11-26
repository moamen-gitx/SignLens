University of Science and Technology
Communications & Information Engineering Program
CSCI 101: Introduction to Computer Science
Final Project
Overview
You are requested to implement a final programming project to demonstrate the programming and computer
science skills you've mastered throughout the course. It is expected that you will be working on something of
interest to you such as a topic related to your educational program, and that the project will reinforce what
you've learned so far. You will be creating a Python program from scratch using what you know about
programming and algorithmic design. Instructors and TAs will be happy to answer any questions and clarify new
programming concepts. However, the program design and coding shall be all yours.
Number of students per team:
- 2 or 3 students. 3-student teams are expected to create projects that are larger in scope (since there
are extra person-hours involved).
- Team members should be in the same section.
- Each team should have a team representative who will be contacted via email.
Requirements:
- You have to implement your idea in Python ONLY
- Your program MUST allow the user to enter any required input parameters either by the command
window and from a file (both options must be allowed).
- You can create a graphical user interface GUI for your program. (Not mandatory)
- Your program inputs MUST be read from a file(s)
- Your program output MUST be printed on the command window and also saved in a file(s).
- Your final project must be divided into set of modules (functions) not a single large file. Each module
should perform a single task.
- Your final project must consist of at least 5*N functions (N is the number of team members) or more.
File input/output is MANDATORY part of the project. Hence, Two of the 5*N functions must be
- A function to read the inputs of your program from a file.
- A function to print your program output to the screen and to a file.
- The total number of lines of code must be at least 75*N lines of code (excluding comments and empty
lines).
- It is not accepted to copy any code from the internet (or any other source) and deliver it as part of
your own project. You can use built in functions.
Page 1

University of Science and Technology
Communications & Information Engineering Program
CSCI 101: Introduction to Computer Science

Final Project

Project Phases
| Phase #  | Project Phase  | Deliverables           | %   | Due     |
| -------- | -------------- | ---------------------- | --- | ------- |
| Phase1   | Project Idea   | Project Idea Proposal  | 5%  | Week 9  |
Friday (end of week)
Phase2  Project Design Phase  Project Design document  20%  Week 11
Friday (end of week)
| Phase3  | Beta Demo  | Demo  | 10%  | Week 13  |
| ------- | ---------- | ----- | ---- | -------- |
On your tutorial day
| Phase4  | Final Report  | Report  | 10%  | Week 15   |
| ------- | ------------- | ------- | ---- | --------- |
On your tutorial day
| Phase4  | Final Demo  | Presentation and Demo  | 30%  | Week 15  |
| ------- | ----------- | ---------------------- | ---- | -------- |
On your tutorial day
| Phase4  | Individual Discussion  | Discussion  | 25%  | Week 15  |
| ------- | ---------------------- | ----------- | ---- | -------- |
On your tutorial day
Program Grading Rubric
●
Program Functionality
o
The program shall be complete and includes the minimum functionality described in your proposal
| o  The program shall perform the functionality you want!      |     |     |     |     |
| ------------------------------------------------------------- | --- | --- | --- | --- |
| o  The program shall run without errors and without crashing  |     |     |     |     |
●  Code Style
| o  The code shall be organized into appropriate functions                  |     |     |     |     |
| -------------------------------------------------------------------------- | --- | --- | --- | --- |
| o  The code shall not be repetitive, with effective use of helper methods  |     |     |     |     |
| o  Variables shall be named appropriately, using appropriate scopes        |     |     |     |     |
| o  Control and logical structures shall be used properly                   |     |     |     |     |
o  The code must be readable with comments (following standard indentation)
●  Code Documentation
o  You must include a README file that explains how to use the program (a user manual)
o
Your program shall include detailed and precise comments

Page 2

University of Science and Technology
Communications & Information Engineering Program
CSCI 101: Introduction to Computer Science
Final Project
o Your comments shall explain the "high-level" functionality/purpose of the code
Late policy
- 25% of the phase grade will be deducted for every late day by maximum 2 days. If a phase is submitted
after the deadline by more than 2 days, no grade will be given.
Submission
- Each team must choose a name that represents them starting from the first phase (project idea and team
formation). We will use this name to identify your team.
- One team member should submit a compressed file (.zip, .rar, ….etc) containing the required files for the
selected phase.
- The compressed file should be named as follows <Section#_Phase#_TeamName.zip>
- Submission should be done through Google classroom/forms by only one member in the team.
Phase1: submit the project proposal template described below
Phase2: submit the project Design template described below
Phase3: Part of your project should be running at this phase. Bring the code and run it in front of your instructor
to show your program capabilities and get feedback for the final phase.
Phase4:
You are requested in this phase to deliver the following things:
1. Report: It should contain 4 sections: (1) Problem Description, (2) How work was distributed among the
team, (3) How your program managed to solve it and (4) How to use your program (short user manual)
2. PowerPoint presentation: Treat the Dr. as a customer who you are convincing to buy your program.
3. Python project files: All .py project files in addition to any other related files. (in one zip file)
After the presentation, you will be requested to go to another room to have your individual discussion with your
TA.
Page 3

University of Science and Technology
Communications & Information Engineering Program
CSCI 101: Introduction to Computer Science
Final Project
Project Proposal Template
ZC - University of Science and Technology Spring 2023
Communications & Information Engineering Program Team: write team number
CSCI 101: Introduction to Computer Science
Project Proposal
Team: <Team Number>
Team Members:
<ID1> <Name1> <email1>
<ID2> <Name2> <email2>
Team Contact:
<team representative email>
Project Description:
1-One or two paragraphs describing the idea of your project
2-The capabilities that your project should provide for the user.
For example:
The application enables the user to:
- Search for ……
- Add data related to …..
- Compare between ……
Page 4

University of Science and Technology
Communications & Information Engineering Program
CSCI 101: Introduction to Computer Science

Final Project

Project Design Template

| ZC - University of Science and Technology  |     |     |     | Spring 2023  |
| ------------------------------------------ | --- | --- | --- | ------------ |
Communications & Information Engineering Program            Team: write team number
| CSCI 101: Introduction to Computer Science  |     |     |     |     |
| ------------------------------------------- | --- | --- | --- | --- |
Project Design Document

Team: <Team Number>
Team Members:
| <ID1>             | <Name1>         <email1>   |     |     |     |
| ----------------- | -------------------------- | --- | --- | --- |
| <ID2>             | <Name2>         <email2>   |     |     |     |
Team Contact: <team representative email>

1-
Create a table for ALL the functions in your project similar to the following table:
2-
Remember that your project must have functions to read/write to/from files

| Function  | Input     | Output        |               | Team      |
| --------- | --------- | ------------- | ------------- | --------- |
| Name      | Parameter | (Return) of   | Description*  | member**  |
|           | s         | the function  |               |           |

getCommon  L1: List  L3: List  This function gets the common  Ahmed Ali ..
|     | L2: List  | cnt: int  | items between two lists and  |     |
| --- | --------- | --------- | ---------------------------- | --- |
their count
Inputs:
L1: list of …….
L2: list of …….
Returns
L3: the common items between
lists L1 and L2
cnt: the count of common
items

The above table is an example of what you should write about EVERY function

|     |     |     |     |     |
| --- | --- | --- | --- | --- |
Page 5
|     |     |     |     |     |
| --- | --- | --- | --- | --- |

University of Science and Technology
Communications & Information Engineering Program
CSCI 101: Introduction to Computer Science
Final Project
*A brief description of what the task the function supposed to do
**Name of team member who should write code of this function
3-
Draw a structure chart for your program such as those found in lecture 8 to show the
hierarchy of functions.
Page 6