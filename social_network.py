class Person:
    '''
    A class representing a person in a social network.
    Attributes:
        name (str): The name of the person.
        friends (list): A list of friends (Person objects).
    Methods:
        add_friend(friend): Adds a friend to the person's friend list.
   '''
    
    def __init__(self, name):
        self.name = name
        self.person = []
    
    def add_friend(self, friend):
        if friend not in self.person:
            self.person.append(friend)


 
class SocialNetwork:
    '''
    A class representing a social network.
    Attributes:
        people (dict): A dictionary mapping names to Person objects.
    Methods:
        add_person(name): Adds a new person to the network.
        add_friendship(person1_name, person2_name): Creates a friendship between two people.
        print_network(): Prints the names of all people and their friends.
    '''
    
    def __init__(self):
        self.person = {}

    def add_person(self, name):
        if name not in self.person:
            self.person[name] = Person(name)

    def add_friendship(self, person1_name, person2_name):
        if person1_name in self.person and person2_name in self.person:
            person1 = self.person[person1_name]
            person2 = self.person[person2_name]
            
            person1.add_friend(person2)
            person2.add_friend(person1)
        else:
            print(f"I'm sorry, one or both names weren't found")

    def print_network(self):
        for person, person_obj in self.person.items():
            person_names = [p.name for p in person_obj.person]
            connected_names = ", ".join(person_names)
            print(f"{person} connects to: {connected_names}")





network = SocialNetwork()
network.add_person("Peppermint Patty")
network.add_person("Charlie Brown")
network.add_person("Snoopy")
network.add_person("Lucy")
network.add_person("Linus")
network.add_person("Woodstock")
network.add_person("Charlie Brown")

network.add_friendship("Charlie Brown", "Snoopy")
network.add_friendship("Peppermint Patty", "Charlie Brown")
network.add_friendship("Snoopy", "Woodstock")
network.add_friendship("Linus", "Marcie")
network.add_friendship("Lucy", "Lucy")
network.add_friendship("Woodstock", "Peppermint Patty")
network.add_friendship("Snoopy", "Woodstock")
network.add_friendship("Charlie Brown", "Linus")

network.print_network()


# A graph is the right data structure to represent a social network because it allows the nodes, or users, to connect to other people and
# gives those people an option to be connected with them back. The nodes do not have to be connected with each other to succesfully work. 
# Different users can be connected to multiple people without an organized path they have to follow. It allows for multi-directional and
# complex connections which is exactly what a social network needs. Other data structures, like lists or trees, would not be as suitble
# for this kind of project because they do not allows nodes to be connected flexibly with one another. Lists can store values in a 
# sequence, but they cannot connect different values to one another like a graph does. Trees are great data structures, but they only have 
# a parent-child relationship and cannot branch out to other nodes or values within the tree. I noticed that this structure doesn't use
# unique ids or keys to store people (at least for right now I'm not sure if it eventuall will). It only goes by the name and doesn't
# shut down or give an error if there is a duplicate name, I think it just overwrites it or ignores it. The print function returned all 
# the values quickly as well and I believe it is O(n) or O(1) time complexity.