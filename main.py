# ============================================
# Mars Rover Survival Challenge
# Final Data Structures Project
# Programmer: Suna Aregay
# Date: 11/29/2026
# ============================================

# Dictionary. every event the rover can run into, and how urgent it is.
# 1 = most urgent, 3 = least urgent. The emergency queue uses these
# numbers to decide which problem gets handled first.
EVENT_SEVERITY = {
    "low battery": 1,
    "dust storm": 1,
    "equipment failure": 1,
    "lost communication": 2,
    "new discovery": 3,
    "blocked route": 2
}


# --------------------------------------------
# Explore - CLL
# --------------------------------------------
class AreaNode:
    def __init__(self, area_name):
        self.area_name = area_name
        self.explored = False # changes to True once the rover surveys it
        self.next = None

class ExplorationTracker:
    def __init__(self):
        self.head = None
        self.tail = None
        #self.current = None

    def add_area(self, area_name):
        new_node = AreaNode(area_name)
        if self.head is None: # The first area points to itself, which makes a circle 
            self.head = new_node
            self.tail = new_node
            new_node.next = new_node
            return 
        # the tail pointer so I can add to the end without walking around the whole circle.
        self.tail.next = new_node
        new_node.next = self.head
        self.tail = new_node
        return 

    def find_area(self, area_name):
        if self.head is None:
            return None
        current = self.head
        while True:
            if current.area_name == area_name:
                return current
            current = current.next
            if current == self.head:
                break
        return None
            
    def traverse_areas(self):

        areas = []

        if self.head is None:
            return areas
        
        current = self.head
        while True:
            status = " Explored" if current.explored else " Unexplored"
            areas.append(current.area_name + status)
            current = current.next
            if current == self.head:
                break
        return areas

    def explore_area(self, area_name):
        area = self.find_area(area_name)
        if area is None:
            return False # no area with that name
        area.explored = True
        return True



# --------------------------------------------
# Navigate - DLL
# --------------------------------------------
class LocationNode:
    def __init__(self, location_name):
        self.location_name = location_name
        self.next = None
        self.prev = None
        self.blocked = False

class NavigationRoute:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None # where the rover is standing right now

    def add_location(self, location_name):
        new_node = LocationNode(location_name)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.current = new_node # the rover starts at the first stop
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node


    def forward_locations(self):
        if self.current is None or self.current.next is None:
            return "There is no next location."
        if self.current.next.blocked:
            return self.current.next.location_name + " is blocked."
        self.current = self.current.next
        return "Moved to " + self.current.location_name

    def backward_locations(self):
        if self.current is None or self.current.prev is None:
            return "There is no previous location."
        self.current = self.current.prev
        return "Moved back to " + self.current.location_name

    def block_next_location(self):
        if self.current is None or self.current.next is None:
            return "There is no next location to block."
        self.current.next.blocked = True
        return self.current.next.location_name + " is now blocked."

    def display_route(self):
        locations = []
        current = self.head
        while current:
            name = current.location_name
            if current.blocked:
                name += " (blocked)"
            locations.append(name)
            current = current.next
        return locations

# --------------------------------------------
# Collect - SLL
# --------------------------------------------

class SampleNode:
    def __init__(self, sample_name):
        self.sample_name = sample_name
        self.next = None

class SampleCollection:
    def __init__(self):
        self.head = None

    def add_sample(self, sample_name):
        new_node = SampleNode(sample_name)
        if self.head is None:
            self.head = new_node
            return 
        current = self.head
        while current.next: # walk to the last sample
            current = current.next
        current.next = new_node

    def display_samples(self):
        samples = []
        current = self.head
        while current:
            samples.append(current.sample_name)
            current = current.next
        return samples

    def search_sample(self, sample_name):
        current = self.head
        while current:
            if current.sample_name == sample_name:
                
                return True
            current = current.next
        return False

    def count_samples(self):
        return len(self.display_samples())

# --------------------------------------------
# Process
# --------------------------------------------
#using a list as storage.
class CommandStack:
    def __init__(self):
        self.commands = []

    def add_command(self, command):
        self.commands.append(command) # push on top

    def pop_command(self):
        if self.commands:
            return self.commands.pop() # take the top one off

        return None 
    
    def display_commands(self):
        return self.commands.copy()

# --------------------------------------------
# Prioritize - Queue
# --------------------------------------------
class Emergency:
    def __init__(self, event_type):
        self.event_type = event_type
        self.severity = EVENT_SEVERITY [event_type] # looked up from the dictionary

    def __str__(self):
        return self.event_type + "(priority " + str(self.severity) + ")"

class EmergencyQueue:
    def __init__(self):
        self.queue = []
        

    # add the event to the back, then sort by severity number so the
        # most urgent one ends up at the front. using sort to keep the
        # original order if ties happen, so equal events are first come, first served.
    def enqueue(self, event):
        self.queue.append(event)
        self.queue.sort(key=lambda item: item.severity)


    def dequeue(self):
        if self.queue:
            return self.queue.pop(0) # take from the front
        return None

    def display_emergencies(self):
        return [str(event) for event in self.queue]


# --------------------------------------------
# Recover
# --------------------------------------------
#Each node holds the name of a problem and its solution. 
class RecoveryTreeNode:
    def __init__(self, event, solution):
        self.event = event
        self.solution = solution
        self.left = None
        self.right = None
class RecoveryTree:
    def __init__(self):
        self.root = None
        self.add("low battery", "Turn on power saving mode.")
        self.add("dust storm", "take shelter.")
        self.add("equipment failure", "Use failsafe protocols")
        self.add("lost communication", "Use the backup radio.")
        self.add("blocked route", "Find another route.")
        self.add("new discovery", "Collect the sample.")

    def add(self, event, solution):
        new_node = RecoveryTreeNode(event, solution)
        if self.root is None:
            self.root = new_node
            return 
        current = self.root
        while True:
            if event < current.event:
                if current.left is None:
                    current.left = new_node
                    return 
                current = current.left
            elif event > current.event:
                if current.right is None:
                    current.right = new_node
                    return 
                current = current.right
            else:
                current.solution = solution
                return  
            
    def search(self, event):
        current = self.root
        while current is not None:
            if event == current.event:
                return current.solution
            elif event < current.event:
                current = current.left
            else:
                current = current.right
        return "No recovery procedure" 
   
# --------------------------------------------
# Decision
# --------------------------------------------
# Each question node has a YES child and a NO child. The leaves (nodes
# with no children) are the actions the rover can choose.
class DecisionNode:
    def __init__(self, question, yes=None, no=None):
        self.question = question
        # Create left and right child references
        self.yes = yes
        self.no = no
   
class DecisionTree:
    def __init__(self):

        # The action/leaf nodes 
        continue_node = DecisionNode("Continue the mission")
        discovery_node = DecisionNode("Collect and record the discovery")
        blocked_node = DecisionNode("Choose another route")
        communication_node = DecisionNode("Try the backup radio")
        battery_node = DecisionNode("Conserve power and return to base")
        storm_node = DecisionNode("Stop and take shelter")
        equipment_node = DecisionNode("Use backup equipment")

        # the questions are built from the bottom up. The most important
        # problems are asked first.
        self.root = DecisionNode("Is there equipment failure?",
                                 equipment_node, 
                                 DecisionNode("Isthere a dust storm?",
                                              storm_node, DecisionNode(
                                                  "is the battery below 15%?", battery_node,
                                                  DecisionNode("is communication lost?", communication_node,
                                                               DecisionNode("Is the routeblocked?", blocked_node,
                                                                            DecisionNode ("is there a new discovery?", discovery_node,
                                                                                          continue_node)))
                                              )))
    # state is a dictionary of True/False values from the rover.
    # The list is in the same order as the questions in the tree so each pass through the loop answers one question.
    def decide(self, state):
            current = self.root
            questions = [("equipment_failure", "yes"),
            ("dust_storm", "yes"),
            ("low_battery", "yes"),
            ("communication_lost", "yes"),
            ("route_blocked", "yes"),
            ("new_discovery", "yes")]
            for key, answer in questions:
                if current.yes is None or current.no is None:
                    break
                if state.get(key, False):
                    current = current.yes
                    break
                current = current.no
            return current.question
 
# --------------------------------------------
# Report
# --------------------------------------------
class Report:
    def __init__(self):
        self.events = [] # list: a running log of what happened, in order
        self.stats = {} # dictionary: current numbers, rebuilt every report
    def add_event(self, message):
        self.events.append(message)

    # Ask the rover and its structures for the latest information
    def show_report(self, rover):
        location = "Unkown"
        if rover.navigator.current:
            location = rover.navigator.current.location_name

        self.stats = {
            "Battery": str(rover.battery) + "%",
            "Current task": rover.current_task,
            "Location": location,
            "Communication": "Online" if rover.communication_online else "Offline",
            "Dust storm": "Active" if rover.dust_storm_active else "Clear",
            "Samples collected": rover.collector.count_samples(),
            "Explored areas": rover.explorer.traverse_areas(),
            "Route": rover.navigator.display_route(),
            "Samples": rover.collector.display_samples()
        }

        #stats = self.build_stats(rover)
        print("\n--- Rover Report ---")
        for key, value in self.stats.items():
            print(key + ": " + str(value))
        print("\n Recent events: ")
        if self.events:
            for event in self.events[-5:]: # only the last five
                print("-", event)
        else:
            print("No events reocrded")

# --------------------------------------------
# Rover - owns every structure and connects them
# --------------------------------------------      
class Rover:
    def __init__(self):
        self.battery = 100
        self.communication_online = True
        self.dust_storm_active = False
        self.equipment_working = True
        self.current_task = "Idle"


        self.explorer = ExplorationTracker()
        self.navigator = NavigationRoute()  
        self.collector = SampleCollection()
        self.commands = CommandStack()
        self.emergencies = EmergencyQueue()
        self.recovery = RecoveryTree()
        self.decider = DecisionTree()
        self.report = Report()
        
        self.start_mission()

    def start_mission(self):
        for area in ["Area 13", "Area 22", "Area 33", "Area 51"]:
            self.explorer.add_area(area)
        for location in ["Dust field", "Crater", "Mountain Peak", "Lake Bed"]:
            self.navigator.add_location(location)
        self.report.add_event("Mission started.")

# Packs the rover's current condition into one dictionary
        # so the decision tree can read it.
    def get_state(self):
        return {
            "low_battery": self.battery < 15,
            "dust_storm": self.dust_storm_active,
            "equipment_failure": not self.equipment_working,
            "communication_lost": not self.communication_online,
            "route_blocked": (
                self.navigator.current is not None
                and self.navigator.current.next is not None
                and self.navigator.current.next.blocked
            ),
            "new_discovery": False
        }

# A new event comes in. Change the rover's condition, then put
        # the emergency in the queue to wait its turn.
    def handle_event(self, event):
        if event not in EVENT_SEVERITY:
            print("unknown event")
            return
        if event == "low battery":
            self.battery = 10
        elif event == "dust storm":
            self.dust_storm_active = True
        elif event == "equipment failure":
            self.equipment_working = False
        elif event == "lost communication":
            self.communication_online = False
        elif event == "blocked route":
            message = self.navigator.block_next_location()
            print(message)
        elif event == "new discovery":
            self.collector.add_sample("New mineral sample")

        self.emergencies.enqueue(Emergency(event))
        self.report.add_event("EVent: " + event)
        print("Event added: " + event)

# Take the MOST URGENT emergency off the queue and fix it
    def handle_emergency(self):
        event = self.emergencies.dequeue()
        if event is None:
            print("no emergencies.")
            return

        solution = self.recovery.search(event.event_type) # BST lookup
        self.current_task = solution
        self.report.add_event("Recovery: " + solution)
        print("Emergency:", event)
        print("Recovery action:", solution)

    def apply_recovery(self, event_type):
        # The tree only tells us WHAT to do. This method actually does it,
        # so the rover is not stuck in the emergency forever.
        if event_type == "low battery":
            self.battery = 100
        elif event_type == "dust storm":
            self.dust_storm_active = False
        elif event_type == "equipment failure":
            self.equipment_working = True
        elif event_type == "lost communication":
            self.communication_online = True
        elif event_type == "blocked route":
            print(self.navigator.remove_blocked_location())
        elif event_type == "new discovery":
            self.collect_sample("New mineral sample")
            self.new_discovery = False
        self.report.add_event("Resolved: " + event_type)

    def explore(self, area_name):
        if self.explorer.explore_area(area_name):
            self.current_task = "Exploring " + area_name
            self.battery = max(0, self.battery - 5)
            self.report.add_event("Explored " + area_name)
            print("Explored ", area_name)
        else:
            print("Area not found.")

    def move_forward(self):
        message = self.navigator.forward_locations()
        self.current_task = message
        self.report.add_event(message)
        print(message)

    def move_backward(self):
        message = self.navigator.backward_locations()
        self.current_task = message
        self.report.add_event(message)
        print(message)

    def collect_sample(self, sample_name):
        self.collector.add_sample(sample_name)
        self.current_task = "Collected " + sample_name
        self.battery = max(0, self.battery - 2)
        self.report.add_event("Collected sample: " + sample_name)
        print("Collected", sample_name)

    def add_command(self, command):
        self.commands.add_command(command)
        print("added added:", command)


    def process_command(self):
        command = self.commands.pop_command() # newest command first
        if command is None:
            print("There are no commands.")
            return

        print("Processing command:", command)
        if command== "explore":
            self.explore("Area 13")
        elif command =="forward":
            self.move_forward()
        elif command == "backward":
            self.move_backward()
        elif command == "collect":
            self.collect_sample("Soil sample")
        elif command == "report":
            self.report.show_report(self)
        else:
            print("Command not recognized.")
    def make_decision(self):
        state= self.get_state()
        decision = self.decider.decide(state)   # walk the decision tree
        self.current_task = decision
        self.report.add_event("Decision: " + decision)
        print("Rover decision:", decision)

    def show_report(self):
        self.report.show_report(self)

# --------------------------------------------
# Main Menu
# --------------------------------------------
def main():
    rover = Rover()

    while True:
        print("\n===== MARS ROVER MENU =====")
        print("1. Explore an area")
        print("2. Move forward")
        print("3. Move backward")
        print("4. collect a sample")
        print("5. Add a command")
        print("6. Process next command")
        print("7. Report an unexpected event")
        print("8. Process next emergency")
        print("9. Make autonomous decision")
        print("10. Show rover report")
        print("11. Exit")    

        choice = input("Choose an option: ")


        if choice == "1":
            area = input("Enter area name (Area 13, Area 22, Area 33, Area 51): ")
            rover.explore(area)
        elif choice == "2":
            rover.move_forward()
        elif choice == "3":
            rover.move_backward()
        elif choice == "4":
            sample = input("Enter sample name: ")
            rover.collect_sample(sample)
        elif choice == "5":
            command = input("Enter command (explore, forward, backward, collect, report): ")
            rover.add_command(command)
        elif choice == "6":
            rover.process_command()
        elif choice == "7":
            event = input(
                "Enter event (low battery, dust storm, equipment failure, "
                "lost communication, blocked route, new discovery): "
            ).lower()
            rover.handle_event(event)
        elif choice == "8":
            rover.handle_emergency()
        elif choice == "9":
            rover.make_decision()
        elif choice == "10":
            rover.show_report()
        elif choice == "11":
            print("Mission ended.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
