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

# Return True if x is in the set, or False otherwise.
    def contains(self):
        pass # empty for now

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



# These operations define an abstract data type, or interface.
# A data structure implements an abstract data type 
# by organizing data in memory and specifying how to perform operations.



def main():
    # modeling_memory()
    arrays()




def arrays():
    

    id_list = [297, 961, 185, 302, 544, 821, 438]
    address=mem.alloc(len(id_list))


    """ TBD B - arrays 
Array implementation checklist:
- Upgrade MemoryBoard with a configurable size and alloc(chunk_size).
- alloc scans only valid starting addresses from 0 through size - chunk_size.
  This upper bound prevents a block from extending past the end of memory.
- For each start, verify every address in the chunk is absent from slots.
  Return the first contiguous free block address; return -1 if none is available.
- Add display() to show each address and either its stored value or "free".
- Create an Array class that holds a MemoryBoard reference, start_address, and length.
- Array.build(values) stores the length, reserves a contiguous block with alloc(),
  and writes each value to consecutive addresses.
- build uses a local current_address so iterating over the values does not change
  start_address, preserving the stable starting point of the array.
- Add read_all() or __str__ to read consecutive array values from memory.
- In arrays(), use MemoryBoard(18), occupy 0, 1, 2, 5, and 7, and build
  [297, 961, 185, 302, 544, 821, 438] in a contiguous Array.
- Call mem.display() and song_array.read_all() to verify the memory layout.
- Add a match menu in main() to select modeling_memory() or arrays().
"""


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