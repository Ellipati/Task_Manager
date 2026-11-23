# Task manager program 'TaskFlow'
This is a simple task manager program designed as a
practice for implementing OOP into projects. 

## Functionality
The program has several options, those being: 
- View tasks
- Add task
- Complete task
- Delete task
- exit

### Task Attributes
Each task has 
- a unique id  
- a displayed completion status
- a title
- a description 
- a priority of either **low**, **medium**, or **high**. 

### Invalid exceptions
- Task titles cannot be empty.
- An empty priority input will automatically be saved as **medium**

### Persistence
The information of the program, including current tasks and the last highest id number are saved to a `.json` and will be remembered on the next initialization, allowing for tasks and id's to be remembered.

## How to run
1. Make sure **Python 3** is installed
2. Download or clone the repository
3. Run `python main.py`
