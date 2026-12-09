class node:
    def __init__(self,data):
        self.data=data
        self.children=[]
    def display(self):
        print(self.data)
        for n in self.children:
            n.display()
    def add_child(self,child):
        self.children.append(child)

node1=node('electronics')
node2=node('tv')
node4=node('computer')
node1.add_child(node2)
node1.add_child(node4)
node3=node('LG')
node2.add_child(node3)
node1.display()
