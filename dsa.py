# dsa from srcmba and brilliant

# mention class on top lvl = global scope = reusable 
# efficient bcoz if its in main it waste time on recreating class instance 


# B - modelling memory  
"""
How to make DS 
T1 
- setup class 
- with set val method 
- with address and val attr

T2 - setup get val method 

Note : 
- to work 1st we needed DS like in case dict
- need to add datatypes like int in some places
- revise to use init method for ds instance creation
- wire it to existing set and get methods
- in set on dict format -> d[k] = v
- this removed need of self var's in set method

T3 - copy 5th val to other address/slots

Note: used matchcase to organize 
the code in sturcture in main block

T4 
- swap val at address 1 and 0 using temp
- set a clear method using pop 
- for removing val from dict
- in pop used none to suppress keyerr

"""

#  MemoryBoard class 
# to simulate how a computer's memory works. 

class MemoryBoard:

    def __init__(self, size: int = 18) -> None:
        self.slots:dict[int, int] = {}
        
        # arrays
        self.size=size

# Store the value 100 in the slot at address O.
    def set_value_at(self,address:int, value:int):
        # d[k] = v
        self.slots[address] = value

    def get_value_at(self,address:int):
        return self.slots[address]

    def clear_value_at(self, address:int):
        self.slots.pop(address, None)

    def alloc(self, chunk_size: int)-> int:
        pass

# B - arrays
"""
DS is a way to organise data in mem
an array occupies one continuous chunk of memory.
An array needs its elements stored in consecutive memory slots.

T1 
to practice mem.alloc
- update size: int = 18 , to make it by default 
- in memory board class 
- setup alloc method with chunk size

"""



def main():
    # modeling_memory()
    arrays()




def arrays():
    id_list = [297, 961, 185, 302, 544, 821, 438]
    address=mem.alloc(len(id_list))

def modeling_memory():

    # We've set up a memory board 
    mem = MemoryBoard()

    while True:
        choice = input(" T1: show set \n T2: show sum \n T3: copy set \n T4: val swap \n = ")

        match choice:
            case "1":
                print(" \n T1: show set ")

                # with values in slots O and 1.
                mem.set_value_at(0, 123)
                mem.set_value_at(1, 321)

                print(f" 0 -> { mem.get_value_at(0)} \n 1 -> {mem.get_value_at(1)}")

            case "2":
                print(" \n T2: show sum ")

                # with values in slots O and 1.
                mem.set_value_at(0, 123)
                mem.set_value_at(1, 321)

                # Get the values from the first two slots, 
                print(f" 0 -> {mem.get_value_at(0)}")
                print(f" 1 -> {mem.get_value_at(1)}")

                x = mem.get_value_at(0)
                y = mem.get_value_at(1)

                # and store their sum in slot 2.
                mem.set_value_at(2, x+y)
                print(f" 2 -> {mem.get_value_at(2)}")
            
            case "3":
                print(" \n T3: copy set ")

                # copy val from address 5 to all other slots
                mem.set_value_at(5, 456)
                value = mem.get_value_at(5)
                
                for address in range(5):
                    mem.set_value_at(address, value)
                    print(f" {address} = {mem.get_value_at(address)}")

            case "4":
                print(" \n T4: val swap")

                mem.set_value_at(0, 899)
                mem.set_value_at(1, 217)
                mem.set_value_at(2, 321)

                print(f"""
                    1 -> {mem.get_value_at(0)}
                    2 -> {mem.get_value_at(1)}
                """)

                # swap vals at addresses 0 and 1 using temp 1 


                mem.set_value_at(2, mem.get_value_at(1))
                mem.set_value_at(1, mem.get_value_at(0))
                mem.set_value_at(0, mem.get_value_at(2))

                print(f"""
                    1 -> {mem.get_value_at(0)}
                    2 -> {mem.get_value_at(1)}
                """)

                mem.clear_value_at(2)


            # = else for matchcase
            case _:  
                break







if __name__ == "__main__":
    main()