# CISC-102-Project-Dinner-Party-

**CISC-121 | Queen's University**

## 🎬 Demo Video

https://github.com/user-attachments/assets/a01d0a69-f977-48ca-b723-f7415ed091f5

[Watch the Project Demonstration](YOUR_VIDEO_LINK)

*Instructions: Replace the link above with your own 30–120 second demonstration video. Show your application in action and explain its main features. You can also upload your video directly by dragging and dropping it into the GitHub README editor.*

## Project Description

**Dinner Party** is an app built with Tkinter that shows how backtracking works. Users add up to five guests, choose which pairs hold grudges, and the program tries to seat everyone at a round table so that no two enemies (guests with grudges) sit side by side. Backtracking was a hard concept for me to learn and visualize: a function calls on itself, it explores, but it's hard to follow these chain of function calls and why and when choices are valid or undone. The app records every step of the search/solution (each guest who sits down, each clash, and each guest leaving the table - backtrack) and lets users move through those steps with 'Back' and 'Next' buttons. The intended users of the program are for students learning recursion and backtracking, and for instructors who want a visual way to explain the algorithm.

## Screenshots

*Figure 1: Main application interface.*

<img width="1000" height="600" alt="interface" src="https://github.com/user-attachments/assets/a1dd0aa8-67dc-4fde-b674-d4d7362478f2" />

*Figure 2: Example of an edited image.*
<img width="1000" height="600" alt="result" src="https://github.com/user-attachments/assets/1f3646c8-dc1e-4622-98c0-efec659f8f9b" />


*Instructions: Capture screenshots of your working application, drag and drop the images and the link will be generated automatically.*

## Features

* Upload an image.
* Adjust image brightness.
* Preview the edited image.
* Reset the image to its original state.

*Instructions: List the main features that you have successfully implemented in your application.*

## Technologies Used

* Python
* Gradio
* Pillow

*Instructions: List the programming language, libraries, frameworks, and other relevant technologies used in your project.*

## Installation and Running the Application

### Prerequisites

* Python 3
* Required Python libraries

### Step 1: Clone the repository

`git clone YOUR\\\_GITHUB\\\_REPOSITORY\\\_LINK`

### Step 2: Install dependencies

`pip install -r requirements.txt`

### Step 3: Run the application

`python app.py`

*Instructions: Provide the exact steps required to run your application. Update the file names, dependencies, and commands according to your project. Someone unfamiliar with your code should be able to run your application by following these instructions.*

## Lessons Learned

While developing this application, I learned how to connect Python functions to a graphical interface. I also learned that an application working under normal conditions does not necessarily mean it works in every situation.

During testing, I discovered that clicking the brightness adjustment button without uploading an image caused the application to crash. I resolved this issue by adding input validation.

### Example Test Cases

|Test Case|Expected Result|Initial Result|Final Status|
|-|-|-|-|
|Upload a valid image|Image appears|Successful|Pass|
|Adjust maximum brightness|Valid edited image|Successful|Pass|
|Edit without uploading an image|Warning message|Application crashed|Fixed|
|Reset after editing|Original image restored|Successful|Pass|

*Instructions: Reflect on your development and testing experience. Consider the following questions:*

* What new programming concepts or skills did you learn?
* What challenges did you encounter?
* What testing approaches did you apply?
* Which test cases failed, and why?
* How did you identify and resolve bugs?
* What would you do differently if you started the project again?

## Opportunities

In the future, I would like to extend this application by:

* Adding contrast and saturation adjustments.
* Supporting additional image formats.
* Improving the user interface.
* Adding an undo and redo feature.

*Instructions: Discuss possible future improvements, additional features, and opportunities to extend your application. These do not need to be implemented for your current submission.*

## Wins

I am particularly proud of successfully connecting the brightness slider to the image preview. I enjoyed experimenting with image processing and was surprised by how a few Python functions could create an interactive application.

Finding and fixing unexpected bugs also helped me become more confident in my programming and problem-solving abilities.

*Instructions: Celebrate your achievements and reflect on your personal experience.*

* What are you most proud of achieving?
* What did you particularly enjoy?
* What surprised you during development?
* Did you accomplish something you initially thought would be difficult?
* How has this project helped you grow as a programmer?

**Aban Zaman**

CISC-121 | Queen's University
## Acknowledgements (If Applicable)

*Provide appropriate credit to external resources, tutorials, libraries, assets, and tools used during the development of your application.*

