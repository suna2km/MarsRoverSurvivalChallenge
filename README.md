# Mission: The Mars Rover Survival Challenge
# <b>Table of Content</b>
- [Program Overview](#program-overview)
- [Features](#features)
- [Data structures used](#data-structures-used)
- [Using the program](#using-the-program)
- [Mission Events](#mission-events)
- [Complexity](#complexity)
- [Testing](#testing)
- [Author](#author)
  
# Program Overview
A text-based control program for an autonomous Mars rover, written in Python. The rover explores areas, tracks its route, collects samples, queues up commands and emergencies, looks up fixes for problems, and makes its own decisions when conditions change. All of it is built on hand-written data structures, with no external libraries.

This is a project for a Data Structures course. The goal was not a graphical simulation of Mars, but the underlying logic that could keep a rover running: how it organizes information, ranks emergencies, and recovers from unexpected events without crashing.

## Features
 
- Explore a loop of survey areas that wraps around forever
- Navigate a route forward and backward, and skip over blocked stops
- Collect and search scientific samples
- Queue commands and run the newest one first
- Rank emergencies so the most urgent one is always handled first
- Look up and apply recovery steps for each type of problem
- Make autonomous decisions from the rover's current condition
- Print a status report with a log of recent events
- Reject bad input (unknown events, commands, areas, blank names, bad menu choices) without crashing

## Data structures used
 
Every structure is implemented by hand, one class per job.
 
| Rover job | Data structure | Class | Why it fits |
|---|---|---|---|
| Explore | Circular linked list | `ExplorationTracker` | The rover keeps resurveying the same areas, so the last one links back to the first |
| Navigate | Doubly linked list | `NavigationRoute` | `next` moves forward, `prev` retraces the route, and both let a blocked stop be unlinked |
| Collect | Singly linked list | `SampleCollection` | Samples are only added at the end and read front to back |
| Process | Stack | `CommandStack` | Last in, first out, so the newest command runs first |
| Prioritize | Queue (kept in severity order) | `EmergencyQueue` | The front of the queue is always the most urgent emergency |
| Recover | Binary search tree | `RecoveryTree` | Problem names are keys, so each fix is found without checking every entry |
| Decide | Decision tree (binary tree) | `DecisionTree` | Yes/no questions about the rover's condition lead to an action |
| Report | List and dictionary | `Report` | A list for the ordered event log, a dictionary for labeled status values |
 
The `Rover` class is the controller. It owns one object of each structure and connects them.

## Using the program
 
The program opens a text menu:
 
| Option | Action | Structure involved |
|---|---|---|
| 1 | Explore an area (Area 13, Area 22, Area 33, Area 51) | Circular linked list |
| 2 | Move forward to the next stop | Doubly linked list |
| 3 | Move backward to the previous stop | Doubly linked list |
| 4 | Collect a sample | Singly linked list |
| 5 | Add a command (`explore`, `forward`, `backward`, `collect`, `report`) | Stack |
| 6 | Process the next command | Stack |
| 7 | Report an unexpected event | Queue |
| 8 | Process the next emergency | Queue and binary search tree |
| 9 | Make an autonomous decision | Decision tree |
| 10 | Show the rover report | List and dictionary |
| 11 | Exit | |
 
The route runs Dust field, Crater, Mountain Peak, Lake Bed, and the rover starts at Dust field.

## Mission events
 
Use option 7 to report any of these events. Each one changes the rover's condition and goes into the emergency queue, where severity decides the order (1 is most urgent).
 
| Event | Severity | What changes | Fix (option 8) | Decision while active (option 9) |
|---|---|---|---|---|
| Low battery | 1 | Battery drops to 10 | Return to base and recharge (battery to 100) | Conserve power and return to base |
| Dust storm | 1 | Storm becomes active | Take shelter (storm cleared) | Stop and take shelter |
| Equipment failure | 1 | Equipment stops working | Use failsafe protocols | Use backup equipment |
| Lost communication | 2 | Communication goes offline | Use the backup radio | Try the backup radio |
| Blocked route | 2 | The next stop is marked blocked | Find another route (the blocked stop is removed from the route) | Choose another route |
| New discovery | 3 | Discovery flag turns on | Collect the sample | Collect and record the discovery |
 
The rover also notices low battery on its own: after exploring or collecting, if the battery is under 15, it adds a low battery emergency to the queue (only once).
### Example
 
```
Event added: dust storm
Event added: equipment failure
Rover decision: Use backup equipment
Emergency: dust storm (priority 1)
Recovery action: Take shelter.
Rover decision: Use backup equipment
Emergency: equipment failure (priority 1)
Recovery action: Use failsafe protocols.
Rover decision: Continue the mission
```
 
The emergency queue decides what gets **fixed first** (ties go to whichever was reported first). The decision tree decides what the rover should **do right now** when several conditions are active, and it asks about equipment and storms before anything else.

## Complexity
 
| Operation | Cost |
|---|---|
| Add area (tail pointer) | O(1) |
| Find area / traverse the circle | O(n) |
| Move forward / backward | O(1) |
| Add or search samples | O(n) |
| Push / pop command | O(1) |
| Enqueue (add, then sort by severity) | O(n log n) |
| Dequeue | O(n) |
| Binary search tree lookup | O(h), about O(log n) if balanced |

## Testing
 
The program was tested through the menu with 21 test cases covering normal operation, invalid input, and every mission event, including combined events such as a dust storm during equipment failure.
 
| Category | Examples |
|---|---|
| Normal use | Explore, move forward and backward, collect, stack order, queue order, report |
| Invalid input | Unknown area, unknown event, unknown command, blank sample name, empty stack and queue, moving past either end of the route, bad menu choice |
| Mission events | Low battery, dust storm, blocked route (reported twice, and at the last stop), lost communication, new discovery, equipment failure, automatic low battery detection |
| Structure checks | The circular list wraps from the last area back to the first |

## Known limitations
 
- The low battery fix recharges the battery but does not walk the rover back to the first stop.
- The decision tree reports its choice. Emergency processing is what actually changes the rover's condition.
- The `explore` command always explores Area 13, and `collect` always collects "Soil sample".
- Moving does not use battery. Only exploring and collecting do.
- Reporting the same event twice queues it twice (the second fix finds nothing left to fix).
 
## Ideas for improvement
 
- Move the rover back to the first stop during a low battery recovery
- Escalate old, low-priority emergencies so they never wait forever
- Add an undo using a second stack
- Charge battery for moving, and track equipment parts separately
- Add automated tests

## Author
**Suna Aregay**  
GitHub: [@suna2km](https://github.com/suna2km)

[Back to top](#table-of-content)
