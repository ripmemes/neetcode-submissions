class Solution:
    def calculate_arrival_time(self, position, speed, target):
        # position +speed*time = target
        # time = ( target - position ) /speed
        return ( target - position ) / speed

    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        fleets = len(position)
        pairs = sorted(zip(position, speed), key=lambda x: x[0], reverse=True)
        # pairs = [list(p) for p in pairs]
        stack = []
        for pos,sp in pairs:
            # we start with the first ones
            # we calculate arrival time
            # IF STACK NOT EMPTY
            # pop time from stack
            # check if earlier or equal in stack
            # if yes, decrement fleets and push back same time
            # if not, decrement fleets 
            # and push new time 
            # IF STACK EMPTY
            # calculate time and push to stack

            is_empty = not stack
            time = self.calculate_arrival_time(pos, sp,target)
            if is_empty: 
                stack.append(time)
            else :
                curr = stack.pop()
                if (time<=curr) :
                    fleets -= 1
                    stack.append(curr)
                else :
                    stack.append(time)
        
        return fleets